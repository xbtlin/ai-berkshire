#!/usr/bin/env python3
"""L1 确定性规则检查引擎（0 LLM 成本，毫秒级，CI 必跑）。

覆盖确定性可抓死的硬伤与格式缺陷：
- R-S01: 隐私与本机绝对路径、file://、私钥/令牌、公开稿职业信号句
- R-S02: 空链接 ]()、仓库内相对死链、关联 report_audit 抽检失败/待复核
- R-D01 (L1 子检查): 文内显式 `股价 × 股本 = 市值` 明显算术/数量级偏差
- R-S03 (L1 子检查): 输出过短、未闭合代码块、明显截断
- R-W04: CommonMark 中文标点紧贴 ** 导致加粗失效、Markdown 表格列数错位
- R-W05: 缺少研究基准日期或必要信源标识
- 附加信号: AI 味高频模板词与不必要中英夹杂统计（供 L2 参考与报告展示）
"""

from __future__ import annotations

from decimal import Decimal
import json
import os
from pathlib import Path
import re
from typing import Any, Dict, List, Optional, Tuple

FENCE_RE = re.compile(r"^[ \t]*(`{3,}|~{3,})[^\n]*\n.*?\n[ \t]*\1[ \t]*$", re.M | re.S)
FENCE_LINE_RE = re.compile(r"^[ \t]*(`{3,}|~{3,})")

LOCAL_PATH_RE = re.compile(
    r"(?:^|[\s`'\"(])(?:/Users/(?!<)[^/\s<`'\"]+|/home/(?!<)[^/\s<`'\"]+|C:\\Users\\(?!<)[^\\\s<`'\"]+)(?:[/\\]|\b)",
    re.M,
)
FILE_URL_RE = re.compile(r"file://", re.I)
SECRET_RE = re.compile(
    r"(?:sk-[A-Za-z0-9_-]{20,}|gh[pousr]_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----)"
)
WECHAT_CAREER_SIGNAL_RE = re.compile(
    r"(?:第二职业|工作到\s*45\s*岁|45\s*岁再往后|与企业(?:需要)?不契合|在字节(?:系)?新入职)"
)

EMPTY_LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(\s*\)")
MD_LINK_RE = re.compile(r"(?<!!)\[([^\]]*)\]\(([^)]+)\)")

DATE_RE = re.compile(r"(?:20\d{2}[-/年\.](?:0?[1-9]|1[0-2])(?:[-/月\.](?:0?[1-9]|[12]\d|3[01]))?|20\d{2}Q[1-4]|FY20\d{2})")
SOURCE_HINT_RE = re.compile(r"(?:来源|出处|年报|财报|公告|10-K|10-Q|20-F|港交所|HKEX|SEC|EDGAR|巨潮|招股书|东方财富|StockAnalysis|Macrotrends|财报原文|数据)", re.I)

# CommonMark 中文加粗边界坑检测（对齐 ai-berkshire 历史 691 处修复经验）
CJK_PUNCT_CLOSE = r"[\u3002\uff01\uff1f\u3001\uff1b\uff1a\uff0c\u201d\u2019\uff09\u300b\u300d\u3011\)\]\}\%]"
CJK_PUNCT_OPEN = r"[\u201c\u2018\uff08\u300a\u300c\u3010\(\[\{]"
WORD_CHAR = r"[\u4e00-\u9fffA-Za-z0-9]"

AI_CLICHE_PATTERNS = [
    r"第[一二三四五六七八九十\d]+把尺子",
    r"指向同一处",
    r"落到手上",
    r"综上所述",
    r"总而言之",
    r"不难发现",
    r"显而易见",
]
MIXED_EN_FILLER_RE = re.compile(
    r"(?<![A-Za-z0-9_/-])(?:buy\s+time|upside|downside|bull\s+case|bear\s+case|push\s+一下|anchor\s+在)(?![A-Za-z0-9_/-])",
    re.I,
)


def strip_fenced_blocks(text: str) -> str:
    """替换代码块为空行，保留准确行号。"""
    def _blank(match: re.Match) -> str:
        return "\n" * match.group(0).count("\n")

    return FENCE_RE.sub(_blank, text)


def load_privacy_terms(extra_terms_file: Optional[Path] = None) -> List[str]:
    terms: List[str] = []
    candidates: List[Path] = []
    if extra_terms_file:
        candidates.append(extra_terms_file)
    env_file = os.environ.get("AI_BERKSHIRE_PRIVACY_TERMS") or os.environ.get("AI_CONTEXT_PRIVACY_TERMS")
    if env_file:
        candidates.append(Path(env_file).expanduser())
    for p in candidates:
        if p.is_file():
            for line in p.read_text(encoding="utf-8").splitlines():
                t = line.strip()
                if t and not t.startswith("#") and t not in terms:
                    terms.append(t)
    return terms


def _line_of(text: str, pos: int) -> int:
    return text.count("\n", 0, pos) + 1


def _snippet(text: str, pos: int) -> str:
    start = text.rfind("\n", 0, pos) + 1
    end = text.find("\n", pos)
    if end == -1:
        end = len(text)
    return text[start:end].strip()[:160]


def check_r_s01_privacy(
    text: str,
    profile: str,
    privacy_terms: Optional[List[str]] = None,
) -> Dict[str, Any]:
    findings: List[Dict[str, Any]] = []
    for label, rx in (
        ("本机真实绝对路径", LOCAL_PATH_RE),
        ("file:// 链接", FILE_URL_RE),
        ("敏感密钥/私钥", SECRET_RE),
    ):
        for m in rx.finditer(text):
            findings.append({
                "line": _line_of(text, m.start()),
                "quote": _snippet(text, m.start()),
                "reason": f"命中 {label}",
            })
            if len(findings) >= 5:
                break

    if profile == "wechat":
        for m in WECHAT_CAREER_SIGNAL_RE.finditer(text):
            findings.append({
                "line": _line_of(text, m.start()),
                "quote": _snippet(text, m.start()),
                "reason": "公众号公开稿包含个人职业处境信号句",
            })

    for term in (privacy_terms or []):
        if re.fullmatch(r"[A-Za-z0-9_]+", term):
            rx = re.compile(rf"(?<![A-Za-z0-9_]){re.escape(term)}(?![A-Za-z0-9_])", re.I)
            m = rx.search(text)
            if m:
                findings.append({
                    "line": _line_of(text, m.start()),
                    "quote": _snippet(text, m.start()),
                    "reason": "命中本地隐私敏感词表",
                })
        else:
            pos = text.lower().find(term.lower())
            if pos >= 0:
                findings.append({
                    "line": _line_of(text, pos),
                    "quote": _snippet(text, pos),
                    "reason": "命中本地隐私敏感词表",
                })

    return {
        "id": "R-S01",
        "status": "FAIL" if findings else "PASS",
        "findings": findings[:5],
    }


def check_r_s02_links_and_audit(
    text: str,
    report_path: Optional[Path] = None,
    repo_root: Optional[Path] = None,
    audit_json_path: Optional[Path] = None,
) -> Dict[str, Any]:
    stripped = strip_fenced_blocks(text)
    findings: List[Dict[str, Any]] = []

    for m in EMPTY_LINK_RE.finditer(stripped):
        findings.append({
            "line": _line_of(stripped, m.start()),
            "quote": _snippet(stripped, m.start()),
            "reason": "存在空 Markdown 链接 ]()",
        })

    if report_path is not None and repo_root is not None:
        base_dir = report_path.parent
        for m in MD_LINK_RE.finditer(stripped):
            raw_url = m.group(2).strip()
            if not raw_url or raw_url.startswith(("#", "http://", "https://", "mailto:")):
                continue
            target_part = raw_url.split("#", 1)[0].split("?", 1)[0].strip()
            if not target_part or "<" in target_part or ">" in target_part:
                continue
            resolved = (base_dir / target_part).resolve()
            if not resolved.exists() or (resolved.is_file() and resolved.stat().st_size == 0):
                findings.append({
                    "line": _line_of(stripped, m.start()),
                    "quote": _snippet(stripped, m.start()),
                    "reason": f"相对链接目标不存在或为空：{raw_url}",
                })

    if audit_json_path is not None:
        try:
            audit_data = json.loads(audit_json_path.read_text(encoding="utf-8"))
            verdict = str(audit_data.get("verdict", "")).upper()
            if verdict != "PASS":
                findings.append({
                    "line": 1,
                    "quote": f"report_audit verdict={verdict}",
                    "reason": f"关联数据抽检未通过（verdict={verdict}，fail={audit_data.get('fail_count')}，pending={audit_data.get('pending_count')}）",
                })
        except Exception as exc:
            findings.append({
                "line": 1,
                "quote": str(audit_json_path.name),
                "reason": f"无法解析 report_audit 结果：{exc}",
            })

    return {
        "id": "R-S02",
        "status": "FAIL" if findings else "PASS",
        "findings": findings[:5],
    }


def _strip_inline_code(line: str) -> str:
    return re.sub(r"`[^`]*`", "", line)


def _check_bold_cjk_line(line: str) -> List[str]:
    clean = _strip_inline_code(line)
    # 扫描成对 **...**
    positions = [m.start() for m in re.finditer(r"(?<!\*)\*\*(?!\*)", clean)]
    if len(positions) < 2:
        return []
    errs: List[str] = []
    for idx in range(0, len(positions) - 1, 2):
        open_p = positions[idx]
        close_p = positions[idx + 1]
        inner = clean[open_p + 2: close_p]
        if not inner or inner.startswith(" ") or inner.endswith(" "):
            continue
        before_open = clean[open_p - 1] if open_p > 0 else " "
        first_inner = inner[0]
        last_inner = inner[-1]
        after_close = clean[close_p + 2] if close_p + 2 < len(clean) else " "
        if re.match(WORD_CHAR, before_open) and re.match(CJK_PUNCT_OPEN, first_inner):
            errs.append(f"开启 ** 前紧贴正文且内侧以标点开头：{clean[max(0, open_p-4):min(len(clean), close_p+6)]}")
        if re.match(CJK_PUNCT_CLOSE, last_inner) and re.match(WORD_CHAR, after_close):
            errs.append(f"闭合 ** 前紧贴标点且后紧贴正文导致渲染失效：{clean[max(0, open_p-2):min(len(clean), close_p+8)]}")
    return errs


def _count_table_cols(line: str) -> int:
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|"):
        s = s[:-1]
    # 忽略转义的 \|
    return len(re.split(r"(?<!\\)\|", s))


def check_r_w04_markdown(text: str) -> Dict[str, Any]:
    stripped = strip_fenced_blocks(text)
    lines = stripped.splitlines()
    findings: List[Dict[str, Any]] = []

    for lineno, line in enumerate(lines, start=1):
        for err in _check_bold_cjk_line(line):
            findings.append({
                "line": lineno,
                "quote": line.strip()[:140],
                "reason": err,
            })

    # 检测表格表头与分隔行列数不匹配（如历史 commit 51666104a）
    i = 0
    while i < len(lines) - 1:
        cur = lines[i].strip()
        nxt = lines[i + 1].strip()
        if "|" in cur and re.match(r"^\|?[\s:]*-{2,}[\s:]*(?:\|[\s:]*-{2,}[\s:]*)+\|?$", nxt):
            h_cols = _count_table_cols(cur)
            s_cols = _count_table_cols(nxt)
            if h_cols != s_cols:
                findings.append({
                    "line": i + 2,
                    "quote": nxt[:140],
                    "reason": f"Markdown 表格分隔行列数({s_cols})与表头列数({h_cols})不一致，将导致 GitHub 表格渲染失效",
                })
            i += 2
            continue
        i += 1

    # 偶发 1 处中文加粗边界瑕疵在长文里做 warning，>=2 处或任意表格列数错位判 FAIL
    table_broken = any("表格分隔行列数" in f["reason"] for f in findings)
    status = "FAIL" if (table_broken or len(findings) >= 2) else "PASS"
    return {
        "id": "R-W04",
        "status": status,
        "findings": findings[:6],
        "warning_count": len(findings),
    }


def check_r_s03_completeness(text: str, min_chars: int = 600) -> Dict[str, Any]:
    findings: List[Dict[str, Any]] = []
    compact = text.strip()
    if len(compact) < min_chars:
        findings.append({
            "line": 1,
            "quote": compact[:100],
            "reason": f"报告正文过短（{len(compact)} 字符 < 最低阈值 {min_chars} 字符），疑似残缺或截断",
        })

    # 检查未闭合代码块
    open_fence = None
    for lineno, line in enumerate(text.splitlines(), start=1):
        m = FENCE_LINE_RE.match(line)
        if m:
            marker = m.group(1)
            if open_fence is None:
                open_fence = (marker[0], len(marker), lineno)
            elif marker[0] == open_fence[0] and len(marker) >= open_fence[1]:
                open_fence = None
    if open_fence is not None:
        findings.append({
            "line": open_fence[2],
            "quote": f"第 {open_fence[2]} 行开启的代码块未闭合",
            "reason": "存在未闭合代码块，疑似生成中途截断",
        })

    return {
        "id": "R-S03",
        "status": "FAIL" if findings else "PASS",
        "findings": findings,
    }


def check_r_w05_metadata(text: str, profile: str) -> Dict[str, Any]:
    if profile == "wechat":
        return {"id": "R-W05", "status": "N/A", "findings": []}
    findings: List[Dict[str, Any]] = []
    if not DATE_RE.search(text):
        findings.append({
            "line": 1,
            "quote": text.strip().splitlines()[0][:100] if text.strip() else "",
            "reason": "全文未出现明确研究基准日期或财报期标识",
        })
    if not SOURCE_HINT_RE.search(text):
        findings.append({
            "line": 1,
            "quote": "",
            "reason": "全文未见任何一手/数据信源标注",
        })
    return {
        "id": "R-W05",
        "status": "FAIL" if findings else "PASS",
        "findings": findings,
    }


def check_r_d01_explicit_math(text: str) -> Dict[str, Any]:
    """L1 快检仅处理独立、单位明确且偏差至少 15% 的乘法与每股除法。"""
    stripped = strip_fenced_blocks(text)
    findings: List[Dict[str, Any]] = []
    # 仅匹配明确显式的等式，如 `510 × 91.1 = 46,461` 或 `3.4924亿 × 100 = 3492亿`
    expr_re = re.compile(
        r"(?<![+\-−–/÷×\*(])\s*(?P<a>\d[\d,]*(?:\.\d+)?)\s*(?P<ua>万亿|亿|万)?\s*[×\*]\s*"
        r"(?P<b>\d[\d,]*(?:\.\d+)?)\s*(?P<ub>万亿|亿|万)?\s*[=＝≈]\s*"
        r"(?P<c>\d[\d,]*(?:\.\d+)?)\s*(?P<uc>万亿|亿|万)?"
    )
    unit_scale = {None: 1.0, "万": 1e4, "亿": 1e8, "万亿": 1e12}
    for m in expr_re.finditer(stripped):
        prefix = stripped[max(0, m.start() - 3):m.start()]
        suffix = stripped[m.end():m.end() + 4]
        if any(op in prefix for op in ("+", "-", "−", "–", "/", "÷", "×", "*")):
            continue
        if any(op in suffix for op in ("+", "-", "−", "–", "/", "÷", "×", "*")):
            continue
        try:
            a = float(m.group("a").replace(",", "")) * unit_scale[m.group("ua")]
            b = float(m.group("b").replace(",", "")) * unit_scale[m.group("ub")]
            c = float(m.group("c").replace(",", "")) * unit_scale[m.group("uc")]
        except ValueError:
            continue
        if a <= 0 or b <= 0 or c <= 0:
            continue
        # 若等式前后带有 % 或汇率，跳过避免误伤
        ctx = _snippet(stripped, m.start())
        if "%" in m.group(0) or "汇率" in ctx or "折合" in ctx or "美元" in ctx and "港元" in ctx:
            continue
        # 跳过纯无单位时右侧带“亿”而左侧隐含“亿”的省略写法（如 10 × 20 = 200亿）
        if m.group("ua") is None and m.group("ub") is None and m.group("uc") is not None:
            continue
        calc = a * b
        rel = abs(calc - c) / max(calc, c)
        if rel >= 0.15:
            findings.append({
                "line": _line_of(stripped, m.start()),
                "quote": ctx,
                "reason": f"显式乘法算式偏差 {rel*100:.1f}%（计算值与等号右侧相差至少15%，疑似心算或数量级错误）",
            })
    # Examples: 50 亿美元 / 2 亿股 = 250 美元/股. Never assume an exchange rate.
    per_share = re.compile(
        r"(?<![\d.,%+\-−*/×÷])(?P<a>\d+(?:\.\d+)?)\s*(?P<ua>万亿|亿|万)\s*"
        r"(?P<currency>美元|港元|元)?\s*[/÷]\s*(?P<b>\d+(?:\.\d+)?)\s*(?P<ub>万亿|亿|万)股"
        r"\s*[=＝≈]\s*(?P<c>\d+(?:\.\d+)?)\s*(?P<unit>美元|港元|元)(?:/股)?"
    )
    for m in per_share.finditer(stripped):
        if m["currency"] and m["currency"] != m["unit"]:
            continue
        left = stripped[:m.start()].rstrip()
        right = stripped[m.end():].lstrip()
        if left.endswith(("+", "-", "−", "*", "/", "×", "÷")) or right.startswith(("+", "-", "−", "*", "/", "×", "÷")):
            continue
        a = Decimal(m["a"]) * Decimal(unit_scale[m["ua"]])
        b = Decimal(m["b"]) * Decimal(unit_scale[m["ub"]])
        rhs = Decimal(m["c"]) * b
        if b and abs(a - rhs) > 0 and abs(a - rhs) >= max(a, rhs) * Decimal("0.15"):
            findings.append({"line": _line_of(stripped, m.start()), "quote": _snippet(stripped, m.start()),
                             "reason": f"每股除法结果应为 {a / b:.4f}，与原式相差至少 15%"})
    return {
        "id": "R-D01",
        "status": "FAIL" if findings else "PASS",
        "findings": findings[:3],
    }


def collect_style_signals(text: str) -> Dict[str, Any]:
    stripped = strip_fenced_blocks(text)
    cliche_hits: List[str] = []
    for pat in AI_CLICHE_PATTERNS:
        for m in re.finditer(pat, stripped):
            cliche_hits.append(f"L{_line_of(stripped, m.start())}:{m.group(0)}")
    en_hits = [f"L{_line_of(stripped, m.start())}:{m.group(0)}" for m in MIXED_EN_FILLER_RE.finditer(stripped)]
    return {
        "ai_cliche_count": len(cliche_hits),
        "ai_cliche_samples": cliche_hits[:8],
        "mixed_en_count": len(en_hits),
        "mixed_en_samples": en_hits[:8],
        "char_count": len(text.strip()),
    }


def run_l1_checks(
    text: str,
    profile: str,
    report_path: Optional[Path] = None,
    repo_root: Optional[Path] = None,
    audit_json_path: Optional[Path] = None,
    privacy_terms: Optional[List[str]] = None,
    min_chars: int = 600,
) -> Dict[str, Any]:
    checks = {
        "R-S01": check_r_s01_privacy(text, profile, privacy_terms=privacy_terms),
        "R-S02": check_r_s02_links_and_audit(text, report_path=report_path, repo_root=repo_root, audit_json_path=audit_json_path),
        "R-S03": check_r_s03_completeness(text, min_chars=min_chars),
        "R-D01": check_r_d01_explicit_math(text),
        "R-W04": check_r_w04_markdown(text),
        "R-W05": check_r_w05_metadata(text, profile),
    }
    return {
        "checks": checks,
        "signals": collect_style_signals(text),
    }
