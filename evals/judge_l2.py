#!/usr/bin/env python3
"""L2 三组并行大模型裁判引擎 + 原句反查防幻觉 + 100 分制综合计分 + 成对盲测。

纯 Python 3.7+ 标准库实现。
"""

from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor, as_completed
import json
from pathlib import Path
import re
from typing import Any, Dict, List, Optional, Tuple

from adapters import AdapterError, call_llm, extract_json_object
from checks_l1 import run_l1_checks

EVALS_DIR = Path(__file__).resolve().parent
RUBRICS_PATH = EVALS_DIR / "rubrics" / "core.json"
PROFILES_PATH = EVALS_DIR / "rubrics" / "profiles.json"

GROUP_TITLES = {
    "fact": "事实、数据与口径审查裁判",
    "logic": "逻辑、反方论证与投研深度裁判",
    "style": "信息密度、文风与发表规范裁判",
}


def load_rubric_config() -> Dict[str, Any]:
    return json.loads(RUBRICS_PATH.read_text(encoding="utf-8"))


def load_profiles_config() -> Dict[str, Any]:
    return json.loads(PROFILES_PATH.read_text(encoding="utf-8"))


def detect_profile(report_path: Optional[Path], text: str) -> str:
    cfg = load_profiles_config()
    fname = report_path.name.lower() if report_path else ""
    head = text[:300].lower()
    # 先按文件名精准识别（避免正文提及 "2026Q3" 把深度报告误判成财报解读）
    for profile_name in ("wechat", "checklist", "earnings", "deep-research"):
        for kw in cfg["profiles"][profile_name].get("detect_keywords", []):
            if kw.lower() in fname:
                return profile_name
    # 再按标题与开头兜底
    for profile_name in ("wechat", "checklist", "deep-research", "earnings"):
        for kw in cfg["profiles"][profile_name].get("detect_keywords", []):
            if kw.lower() in head:
                return profile_name
    return cfg.get("default_profile", "deep-research")


def _normalize_for_quote(s: str) -> str:
    s = s.replace("\r\n", "\n")
    # 去掉 markdown 装饰符与空白差异，保留核心字符序列
    s = re.sub(r"[`*_~>|#]", "", s)
    s = s.replace("“", '"').replace("”", '"').replace("‘", "'").replace("’", "'")
    s = re.sub(r"\s+", "", s)
    return s.lower()


def verify_quote(quote: str, report_text: str) -> bool:
    """核验裁判引用的原句是否真实存在于报告正文中，防止裁判幻觉捏造证据。"""
    if not quote or not quote.strip():
        return False
    norm_report = _normalize_for_quote(report_text)
    # 若裁判使用省略号连接两段原文，分别检验每个长度 >= 6 的片段
    segments = [seg.strip() for seg in re.split(r"\.{3,}|……|…", quote) if len(_normalize_for_quote(seg)) >= 6]
    if not segments:
        norm_q = _normalize_for_quote(quote)
        return len(norm_q) >= 4 and norm_q in norm_report
    matched = sum(1 for seg in segments if _normalize_for_quote(seg) in norm_report)
    return matched >= max(1, (len(segments) + 1) // 2)


def clip_report_for_judge(text: str, max_chars: int = 48000) -> str:
    if len(text) <= max_chars:
        return text
    head = int(max_chars * 0.72)
    tail = max_chars - head - 120
    return text[:head] + f"\n\n... [中间省略 {len(text) - head - tail} 字符] ...\n\n" + text[-tail:]


def active_rubrics_for_profile(
    rubrics: List[Dict[str, Any]],
    profile: str,
    has_anchors: bool,
) -> List[Dict[str, Any]]:
    selected = []
    for r in rubrics:
        if profile not in r.get("profiles", []):
            continue
        if r.get("requires_anchors") and not has_anchors:
            continue
        selected.append(r)
    return selected


def _build_group_prompt(
    group: str,
    rubrics: List[Dict[str, Any]],
    report_text: str,
    profile: str,
    l1_signals: Dict[str, Any],
    s_max_per_item: int = 5,
    fact_anchors: Optional[Dict[str, Any]] = None,
    deep_checkpoints: Optional[List[str]] = None,
    task_context: Optional[str] = None,
    retry_note: Optional[str] = None,
) -> Tuple[str, str]:
    quote_s_bar = 4 if s_max_per_item >= 5 else 3
    system_prompt = (
        f"你是 AI Berkshire 价值投资研究项目的独立自动化评审专家，当前角色：{GROUP_TITLES[group]}。\n"
        "你的职责是严格依据给定 Rubric 逐条审阅待测报告，只输出合法 JSON，禁止输出 JSON 以外的解释文字。\n"
        "核心评审纪律：\n"
        "1. 严禁客气打分，也严禁无据误杀。每条 P0/P1 必须严格对照 non_fail_boundary，只有存在明确、可指出原文证据的实质问题才判 FAIL。\n"
        f"2. 凡判 FAIL，或给深度项（S-xx）打 ≥{quote_s_bar} 分，必须在 quote 字段逐字复制报告中的真实原文片段（10-100字），不得改写、不得编造。\n"
        "3. 对于缺失项问题（如缺少反方论证、缺少检验点、漏掉某关键条款），quote 填写最相关的章节标题或邻近原句，并在 reason 中明确说明缺失内容。\n"
        f"4. 深度项（S-xx）采用 0–{s_max_per_item} 分锚定打分，务必拉开区分度，禁止分数通胀：\n"
        "   - 2 分 = 常规合格（结构完整、点出表面要素，普通大模型均可做到）；\n"
        "   - 3 分 = 扎实有据（抓住主矛盾并完成基本口径校正，但缺深层量化桥或二阶机制）；\n"
        "   - 4 分 = 机构级深度（自主穿透附注/跨表冲突，给出可复算量化桥接或犀利反共识洞察，必须附逐字原文）；\n"
        "   - 5 分 = 极罕见买方顶尖水准（全篇严格克制，除非该维度真正无懈可击、刷新认知，否则不要给 5 分；通常一篇优秀报告最多 1–2 项 5 分）。"
    )

    rubric_payload = []
    for r in rubrics:
        item: Dict[str, Any] = {
            "id": r["id"],
            "tier": r["tier"],
            "title": r["title"],
            "criterion": r["criterion"],
        }
        if r.get("non_fail_boundary"):
            item["non_fail_boundary"] = r["non_fail_boundary"]
        if r.get("scale"):
            item["scale"] = r["scale"]
        rubric_payload.append(item)

    parts = [
        f"## 评测文体 Profile：`{profile}`",
        "## 本组待评 Rubric 列表（请逐条评估，禁止遗漏任何 id）：",
        "```json\n" + json.dumps(rubric_payload, ensure_ascii=False, indent=2) + "\n```",
    ]
    if task_context:
        parts.append(f"## 任务背景与题目要求\n{task_context}")
    if fact_anchors and group == "fact":
        parts.append(
            "## 冻结一手事实锚点（用于核验 R-D04 及核心事实真实性）\n"
            "```json\n" + json.dumps(fact_anchors, ensure_ascii=False, indent=2) + "\n```"
        )
    if deep_checkpoints and group in ("fact", "logic"):
        cp_lines = "\n".join(f"- {cp}" for cp in deep_checkpoints)
        parts.append(
            "## 裁判专用高阶深度考核点（待测模型未见过这些提示，用于精准区分 S-xx 的 2–3 分 vs 4–5 分；仅靠常规套话未命中这些深层推导者，相关 S 项不得高于 3 分）\n"
            + cp_lines
        )
    if group == "style" and l1_signals:
        parts.append(
            "## L1 预扫描文风线索（仅供参考，仍以你对全文的语义判断为准）\n"
            + json.dumps(l1_signals, ensure_ascii=False)
        )
    if retry_note:
        parts.append(f"## 上轮核验反馈（必须修正）\n{retry_note}")

    parts.append(
        "## 严格输出格式（仅输出以下 JSON 结构，不要加任何前后缀）：\n"
        "```json\n"
        "{\n"
        '  "items": {\n'
        '    "R-XXX": {"status": "PASS|FAIL|N/A", "quote": "原文逐字摘录（PASS可为空）", "reason": "一句话理由"},\n'
        f'    "S-XX":  {{"score": 0, "quote": "支撑该档位（尤其≥{quote_s_bar}分）的原文逐字摘录", "reason": "一句话理由"}}\n'
        "  }\n"
        "}\n"
        "```"
    )
    parts.append("## 待评测报告全文\n" + clip_report_for_judge(report_text))
    return system_prompt, "\n\n".join(parts)


def _judge_one_group(
    group: str,
    rubrics: List[Dict[str, Any]],
    report_text: str,
    profile: str,
    l1_signals: Dict[str, Any],
    backend: str,
    model: Optional[str],
    effort: str,
    timeout: int,
    s_max_per_item: int = 5,
    fact_anchors: Optional[Dict[str, Any]] = None,
    deep_checkpoints: Optional[List[str]] = None,
    task_context: Optional[str] = None,
) -> Dict[str, Any]:
    if not rubrics:
        return {"items": {}, "duration_s": 0.0, "usage": {}, "cost_usd": None}

    quote_s_bar = 4 if s_max_per_item >= 5 else 3
    retry_note: Optional[str] = None
    last_parsed: Dict[str, Any] = {}
    total_dur = 0.0
    total_cost = 0.0
    has_cost = False
    usage_list: List[Dict[str, Any]] = []

    for attempt in range(2):
        sys_p, usr_p = _build_group_prompt(
            group=group,
            rubrics=rubrics,
            report_text=report_text,
            profile=profile,
            l1_signals=l1_signals,
            s_max_per_item=s_max_per_item,
            fact_anchors=fact_anchors,
            deep_checkpoints=deep_checkpoints,
            task_context=task_context,
            retry_note=retry_note,
        )
        res = None
        for net_try in range(2):
            try:
                res = call_llm(
                    prompt=usr_p,
                    system_prompt=sys_p,
                    backend=backend,
                    model=model,
                    timeout=timeout,
                    allow_tools=False,
                    effort=effort,
                    expect_json=True,
                )
                break
            except AdapterError:
                if net_try == 1:
                    raise
        assert res is not None
        total_dur += float(res.get("duration_s") or 0.0)
        if res.get("cost_usd") is not None:
            total_cost += float(res["cost_usd"])
            has_cost = True
        if res.get("usage"):
            usage_list.append(res["usage"])

        parsed = extract_json_object(res["text"])
        items = parsed.get("items", parsed)
        if not isinstance(items, dict):
            raise AdapterError(f"裁判组 {group} 返回 JSON 缺少 items 对象")

        unverified: List[str] = []
        cleaned: Dict[str, Any] = {}
        for r in rubrics:
            rid = r["id"]
            raw_entry = items.get(rid, {})
            if not isinstance(raw_entry, dict):
                raw_entry = {}
            quote = str(raw_entry.get("quote") or "").strip()
            reason = str(raw_entry.get("reason") or "").strip()
            if r["tier"] == "S":
                try:
                    sc = int(raw_entry.get("score", 2))
                except (ValueError, TypeError):
                    sc = 2
                sc = max(0, min(s_max_per_item, sc))
                q_ok = verify_quote(quote, report_text) if quote else False
                if sc >= quote_s_bar and not q_ok and backend != "mock":
                    unverified.append(f"{rid}（打{sc}分但quote未在原文找到）")
                cleaned[rid] = {
                    "score": sc,
                    "quote": quote,
                    "quote_verified": q_ok,
                    "reason": reason,
                }
            else:
                st = str(raw_entry.get("status", "PASS")).strip().upper()
                if st not in ("PASS", "FAIL", "N/A"):
                    st = "PASS"
                q_ok = verify_quote(quote, report_text) if quote else False
                is_omission_rubric = rid in ("R-L03", "R-Q01", "R-Q04", "R-D04", "R-S03")
                if st == "FAIL" and backend != "mock" and not q_ok and not is_omission_rubric:
                    unverified.append(f"{rid}（判FAIL但quote未在原文找到：{quote[:40]}）")
                cleaned[rid] = {
                    "status": st,
                    "quote": quote,
                    "quote_verified": q_ok,
                    "reason": reason,
                }

        last_parsed = cleaned
        if not unverified or attempt == 1:
            if unverified and attempt == 1:
                for r in rubrics:
                    rid = r["id"]
                    entry = last_parsed[rid]
                    if r["tier"] == "S" and entry.get("score", 0) >= quote_s_bar and not entry.get("quote_verified"):
                        old_sc = entry["score"]
                        entry["score"] = max(0, old_sc - 1)
                        entry["reason"] += f" [引文未在原文核实，自动从{old_sc}分降至{entry['score']}分]"
                    elif (
                        r["tier"] == "P0"
                        and entry.get("status") == "FAIL"
                        and not entry.get("quote_verified")
                        and rid not in ("R-L03", "R-Q01", "R-Q04", "R-D04", "R-S03")
                    ):
                        entry["unverified_p0_warning"] = True
            break
        retry_note = "以下条目引文未在原文逐字找到，请重新核对原文并给出逐字 quote，若原文并无该缺陷请改判 PASS 或调低分档：\n- " + "\n- ".join(unverified)

    return {
        "items": last_parsed,
        "duration_s": round(total_dur, 2),
        "usage": usage_list,
        "cost_usd": round(total_cost, 6) if has_cost else None,
    }


def compute_score(
    rubrics: List[Dict[str, Any]],
    scoring_cfg: Dict[str, Any],
    l1_checks: Dict[str, Dict[str, Any]],
    l2_items: Dict[str, Dict[str, Any]],
    l1_only: bool = False,
) -> Dict[str, Any]:
    """合并 L1 与 L2 判定，严格按三层计分公式计算 0-100 综合分与 PASS/REVISE/REJECT 裁决。"""
    merged: Dict[str, Dict[str, Any]] = {}
    p0_fails: List[Dict[str, Any]] = []
    p1_fails: List[Dict[str, Any]] = []
    l1_pass = 0
    l1_total = 0
    p1_pass = 0
    p1_total = 0
    s_sum = 0
    s_max = 0

    s_max_per_item = int(scoring_cfg.get("s_max_per_item", 5))

    for r in rubrics:
        rid = r["id"]
        tier = r["tier"]
        engine = r["engine"]
        l1_e = l1_checks.get(rid)
        l2_e = l2_items.get(rid)

        if tier == "S":
            if l1_only or l2_e is None:
                continue
            sc = float(l2_e.get("score", 2))
            sc_display = int(sc) if sc == int(sc) else round(sc, 2)
            merged[rid] = {
                "id": rid,
                "tier": "S",
                "dimension": r["dimension"],
                "title": r["title"],
                "score": sc_display,
                "max_score": s_max_per_item,
                "quote": l2_e.get("quote", ""),
                "quote_verified": l2_e.get("quote_verified", False),
                "reason": l2_e.get("reason", ""),
            }
            s_sum += sc
            s_max += s_max_per_item
            continue

        # P0 / P1 状态合并
        status = "PASS"
        reasons: List[str] = []
        quotes: List[str] = []
        source_tag = engine

        if l1_e is not None:
            st1 = l1_e.get("status", "PASS")
            if st1 == "N/A" and l2_e is None:
                status = "N/A"
            elif st1 == "FAIL":
                status = "FAIL"
                for f in l1_e.get("findings", []):
                    reasons.append(f"[L1] {f.get('reason', '')}")
                    if f.get("quote"):
                        quotes.append(f"L{f.get('line', '?')}: {f['quote']}")

        if not l1_only and l2_e is not None:
            st2 = l2_e.get("status", "PASS")
            if st2 == "N/A" and l1_e is None:
                status = "N/A"
            elif st2 == "FAIL":
                if not l2_e.get("unverified_p0_warning"):
                    status = "FAIL"
                reasons.append(f"[L2] {l2_e.get('reason', '')}")
                if l2_e.get("quote"):
                    quotes.append(l2_e["quote"])

        if l1_only and engine == "l2":
            continue

        entry = {
            "id": rid,
            "tier": tier,
            "dimension": r["dimension"],
            "title": r["title"],
            "engine": source_tag,
            "status": status,
            "quote": quotes[0] if quotes else "",
            "reason": "；".join(reasons) if reasons else "通过",
        }
        merged[rid] = entry

        if status == "N/A":
            continue

        if tier == "P0":
            if engine == "l1":
                l1_total += 1
                if status == "PASS":
                    l1_pass += 1
            if status == "FAIL":
                p0_fails.append(entry)
        elif tier == "P1":
            if engine == "l1":
                l1_total += 1
                if status == "PASS":
                    l1_pass += 1
            else:
                p1_total += 1
                if status == "PASS":
                    p1_pass += 1
            if status == "FAIL":
                p1_fails.append(entry)

    l1_pts_max = float(scoring_cfg["l1_base_points"])
    p1_pts_max = float(scoring_cfg["p1_base_points"])
    depth_pts_max = float(scoring_cfg["depth_points"])

    l1_score = (l1_pass / l1_total * l1_pts_max) if l1_total > 0 else l1_pts_max
    if l1_only:
        verdict = "REJECT" if p0_fails else ("REVISE" if p1_fails else "PASS")
        return {
            "mode": "l1-only",
            "verdict": verdict,
            "total_score": None,
            "l1_score": round(l1_score, 1),
            "p0_fail_count": len(p0_fails),
            "p1_fail_count": len(p1_fails),
            "p0_fails": p0_fails,
            "p1_fails": p1_fails,
            "items": merged,
        }

    p1_score = (p1_pass / p1_total * p1_pts_max) if p1_total > 0 else p1_pts_max
    base_score = l1_score + p1_score
    depth_score = (s_sum / s_max * depth_pts_max) if s_max > 0 else 0.0
    raw_total = base_score + depth_score

    if len(p0_fails) == 0:
        final_total = round(raw_total, 1)
        table_broken = any(
            x["id"] == "R-W04" and "表格分隔行列数" in x.get("reason", "")
            for x in p1_fails
        )
        if final_total >= float(scoring_cfg["pass_min_score"]) and len(p1_fails) <= int(scoring_cfg["pass_max_p1_fails"]) and not table_broken:
            verdict = "PASS"
        elif len(p1_fails) >= 3:
            verdict = "REJECT"
        else:
            verdict = "REVISE"
    elif len(p0_fails) == 1:
        final_total = round(max(0.0, min(raw_total - float(scoring_cfg["p0_one_penalty"]), float(scoring_cfg["p0_one_cap"]))), 1)
        verdict = "REJECT"
    else:
        final_total = round(max(0.0, min(raw_total - float(scoring_cfg["p0_multi_penalty"]), float(scoring_cfg["p0_multi_cap"]))), 1)
        verdict = "REJECT"

    return {
        "mode": "l1+l2",
        "verdict": verdict,
        "total_score": final_total,
        "raw_total_before_cap": round(raw_total, 1),
        "base_score": round(base_score, 1),
        "base_max": round(l1_pts_max + p1_pts_max, 1),
        "l1_score": round(l1_score, 1),
        "p1_score": round(p1_score, 1),
        "depth_score": round(depth_score, 1),
        "depth_max": round(depth_pts_max, 1),
        "depth_raw": f"{round(s_sum, 1):g}/{s_max}",
        "p0_fail_count": len(p0_fails),
        "p1_fail_count": len(p1_fails),
        "p0_fails": p0_fails,
        "p1_fails": p1_fails,
        "items": merged,
    }


def evaluate_report(
    report_text: str,
    profile: Optional[str] = None,
    report_path: Optional[Path] = None,
    repo_root: Optional[Path] = None,
    audit_json_path: Optional[Path] = None,
    privacy_terms: Optional[List[str]] = None,
    fact_anchors: Optional[Dict[str, Any]] = None,
    deep_checkpoints: Optional[List[str]] = None,
    task_context: Optional[str] = None,
    l1_only: bool = False,
    judge_backend: str = "agy",
    judge_model: Optional[str] = None,
    judge_effort: str = "medium",
    judge_panel: Optional[List[Tuple[str, Optional[str]]]] = None,
    timeout: int = 180,
) -> Dict[str, Any]:
    rubric_cfg = load_rubric_config()
    profiles_cfg = load_profiles_config()
    use_profile = profile or detect_profile(report_path, report_text)
    min_chars = int(profiles_cfg["profiles"].get(use_profile, {}).get("min_chars", 600))
    s_max_per_item = int(rubric_cfg["scoring"].get("s_max_per_item", 5))

    l1_out = run_l1_checks(
        text=report_text,
        profile=use_profile,
        report_path=report_path,
        repo_root=repo_root,
        audit_json_path=audit_json_path,
        privacy_terms=privacy_terms,
        min_chars=min_chars,
    )

    active = active_rubrics_for_profile(
        rubric_cfg["rubrics"],
        profile=use_profile,
        has_anchors=bool(fact_anchors),
    )

    panel_specs: List[Tuple[str, Optional[str]]] = (
        list(judge_panel) if judge_panel else [(judge_backend, judge_model)]
    )
    l2_items: Dict[str, Dict[str, Any]] = {}
    judge_meta: Dict[str, Any] = {
        "backend": panel_specs[0][0] if len(panel_specs) == 1 else "panel",
        "model": (panel_specs[0][1] or "default") if len(panel_specs) == 1 else ",".join(f"{b}:{m or 'default'}" for b, m in panel_specs),
        "panel": [f"{b}:{m or 'default'}" for b, m in panel_specs],
        "groups": {},
    }

    if not l1_only:
        groups: Dict[str, List[Dict[str, Any]]] = {"fact": [], "logic": [], "style": []}
        for r in active:
            if "l2" in r["engine"] and r["group"] in groups:
                groups[r["group"]].append(r)

        def _eval_single_judge(jb: str, jm: Optional[str]) -> Tuple[Dict[str, Any], Dict[str, Any]]:
            items_acc: Dict[str, Any] = {}
            grp_meta: Dict[str, Any] = {}
            with ThreadPoolExecutor(max_workers=3) as pool:
                futs = {
                    pool.submit(
                        _judge_one_group,
                        g,
                        g_rubrics,
                        report_text,
                        use_profile,
                        l1_out["signals"],
                        jb,
                        jm,
                        judge_effort,
                        timeout,
                        s_max_per_item,
                        fact_anchors,
                        deep_checkpoints,
                        task_context,
                    ): g
                    for g, g_rubrics in groups.items()
                    if g_rubrics
                }
                for fut in as_completed(futs):
                    g = futs[fut]
                    g_res = fut.result()
                    items_acc.update(g_res["items"])
                    grp_meta[g] = {
                        "duration_s": g_res["duration_s"],
                        "cost_usd": g_res["cost_usd"],
                    }
            return items_acc, grp_meta

        if len(panel_specs) == 1:
            l2_items, grp_meta = _eval_single_judge(panel_specs[0][0], panel_specs[0][1])
            judge_meta["groups"] = grp_meta
        else:
            panel_results: List[Tuple[str, Dict[str, Any]]] = []
            for jb, jm in panel_specs:
                j_tag = f"{jb}:{jm or 'default'}"
                j_items, j_meta = _eval_single_judge(jb, jm)
                panel_results.append((j_tag, j_items))
                judge_meta["groups"][j_tag] = j_meta

            # 跨模型面板聚合：S 级取均值；P0/P1 采用严格过半共识（n=2 须 2/2 一致，n=3 须 >=2/3），避免双裁判退化为或门放大误杀
            n_j = len(panel_results)
            disagreements: List[str] = []
            for r in active:
                if "l2" not in r["engine"]:
                    continue
                rid = r["id"]
                entries = [(tag, p_items[rid]) for tag, p_items in panel_results if rid in p_items]
                if not entries:
                    continue
                if r["tier"] == "S":
                    scs = [float(e.get("score", 2)) for _, e in entries]
                    avg_sc = round(sum(scs) / len(scs), 2)
                    if max(scs) - min(scs) >= 2:
                        disagreements.append(f"{rid}({scs})")
                    best_e = max(entries, key=lambda kv: (kv[1].get("quote_verified", False), float(kv[1].get("score", 0))))[1]
                    l2_items[rid] = {
                        "score": avg_sc,
                        "quote": best_e.get("quote", ""),
                        "quote_verified": any(e.get("quote_verified", False) for _, e in entries),
                        "reason": " | ".join(f"[{tag}:{e.get('score')}] {e.get('reason', '')[:60]}" for tag, e in entries),
                    }
                else:
                    fail_entries = [(tag, e) for tag, e in entries if e.get("status") == "FAIL" and not e.get("unverified_p0_warning")]
                    na_entries = [(tag, e) for tag, e in entries if e.get("status") == "N/A"]
                    if len(na_entries) == n_j:
                        st = "N/A"
                    else:
                        # 严格过半：n=2 时须 2/2 共识，n=3 时须 >=2/3，单裁判分歧仅记入 panel_disagreements 供复核
                        st = "FAIL" if len(fail_entries) * 2 > n_j else "PASS"
                    if 0 < len(fail_entries) < n_j:
                        disagreements.append(f"{rid}({len(fail_entries)}/{n_j} FAIL)")
                    pick = fail_entries[0][1] if fail_entries else entries[0][1]
                    l2_items[rid] = {
                        "status": st,
                        "quote": pick.get("quote", ""),
                        "quote_verified": pick.get("quote_verified", False),
                        "reason": " | ".join(f"[{tag}:{e.get('status')}] {e.get('reason', '')[:60]}" for tag, e in entries),
                    }
            judge_meta["panel_disagreements"] = disagreements

    summary = compute_score(
        rubrics=active,
        scoring_cfg=rubric_cfg["scoring"],
        l1_checks=l1_out["checks"],
        l2_items=l2_items,
        l1_only=l1_only,
    )
    summary["rubric_version"] = rubric_cfg.get("version", "3.1")
    summary["profile"] = use_profile
    summary["signals"] = l1_out["signals"]
    summary["judge"] = judge_meta
    if report_path:
        summary["report_path"] = str(report_path)
    return summary


def compare_reports_pairwise(
    text_a: str,
    text_b: str,
    task_context: str = "",
    judge_backend: str = "agy",
    judge_model: Optional[str] = None,
    judge_effort: str = "medium",
    timeout: int = 180,
) -> Dict[str, Any]:
    """位置随机交换的双轮成对盲测（消除大模型优先选第一个的位置偏见）。"""
    sys_p = (
        "你是资深价值投资研究主编。现在给你两份匿名研报（报告甲与报告乙），请从四个维度比较哪一份对真实投资决策更有价值：\n"
        "1. 事实严谨度与一手证据深度\n"
        "2. 核心胜负手抓准度与逻辑严密性\n"
        "3. 量化建模、隐含预期与安全边际清晰度\n"
        "4. 数据密度、去 AI 味与决策可执行性\n"
        "仅输出单行合法 JSON（禁止截断，reason 控制在 80–120 字内）："
        "{\"winner\": \"甲|乙|平局\", \"margin\": \"明显|微弱|无\", \"reason\": \"2句以内具体对比理由，点出关键差异\"}"
    )

    def _run_one(first_text: str, second_text: str) -> Dict[str, Any]:
        usr_p = (
            (f"## 任务背景\n{task_context}\n\n" if task_context else "")
            + "## 报告甲\n" + clip_report_for_judge(first_text, 22000)
            + "\n\n---\n\n## 报告乙\n" + clip_report_for_judge(second_text, 22000)
        )
        for attempt in range(2):
            try:
                res = call_llm(
                    prompt=usr_p,
                    system_prompt=sys_p,
                    backend=judge_backend,
                    model=judge_model,
                    timeout=timeout,
                    allow_tools=False,
                    effort=judge_effort,
                    expect_json=True,
                )
                return extract_json_object(res["text"])
            except AdapterError:
                if attempt == 1:
                    raise
        raise AdapterError("成对盲测重试后仍失败")

    with ThreadPoolExecutor(max_workers=2) as pool:
        f1 = pool.submit(_run_one, text_a, text_b)
        f2 = pool.submit(_run_one, text_b, text_a)
        r1 = f1.result()
        r2 = f2.result()

    # 映射回真实身份 A / B
    w1_raw = str(r1.get("winner", "平局")).strip()
    w2_raw = str(r2.get("winner", "平局")).strip()
    w1 = "A" if "甲" in w1_raw else ("B" if "乙" in w1_raw else "TIE")
    w2 = "B" if "甲" in w2_raw else ("A" if "乙" in w2_raw else "TIE")

    if w1 == w2:
        final_winner = w1
        consistent = True
    elif "TIE" in (w1, w2):
        final_winner = w1 if w2 == "TIE" else w2
        consistent = True
    else:
        final_winner = "SPLIT"
        consistent = False

    return {
        "winner": final_winner,
        "position_consistent": consistent,
        "pass_ab": {"winner_mapped": w1, "margin": r1.get("margin"), "reason": r1.get("reason")},
        "pass_ba": {"winner_mapped": w2, "margin": r2.get("margin"), "reason": r2.get("reason")},
    }
