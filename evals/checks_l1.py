#!/usr/bin/env python3
"""L1 确定性规则检查引擎（0 LLM 成本，毫秒级，CI 必跑）。

覆盖确定性可抓死的硬伤与格式缺陷：
- R-S01: 隐私与本机绝对路径、file://、私钥/令牌、公开稿职业信号句
- R-S02: 空链接 ]()、仓库内相对死链、关联 report_audit 抽检失败/待复核
- R-D01 (L1 子检查): 单步显式等式的正负号、比例和数量级核验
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
from typing import Any, Dict, List, NamedTuple, Optional, Tuple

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


# Scan single-line, single-operation equations only. Units are explicit, or
# matching on both sides. Never infer an exchange rate or run model-supplied code.
_CURRENCY = {"人民币": "CNY", "元": "CNY", "¥": "CNY", "RMB": "CNY", "CNY": "CNY",
             "美元": "USD", "美金": "USD", "US$": "USD", "$": "USD", "USD": "USD",
             "港元": "HKD", "港币": "HKD", "HK$": "HKD", "HKD": "HKD"}
_SIZE = {"": 1, "千": 10**3, "万": 10**4, "百万": 10**6, "千万": 10**7, "亿": 10**8, "万亿": 10**12}
_RATES = {"%": 100, "百分点": 100, "个百分点": 100, "PCT": 100, "BP": 10000, "BPS": 10000, "基点": 10000, "个基点": 10000}
_CCY = "|".join(map(re.escape, _CURRENCY))
_ITEMS = frozenset("吨台家辆件户套个张笔座部箱单间桶人只片瓶") | {"平方米"}
_COUNT = "(?:" + "|".join(sorted(_ITEMS | {"股"})) + ")"
_LITERAL = (
    rf"([+-]?) ?(?:({_CCY}) ?)?"
    r"([0-9]{1,3}(?:,[0-9]{3}){1,6}|[0-9]{1,20})(?:\.([0-9]{1,14}))?"
    r"(?: ?(万亿|百万|千万|亿|万|千))?"
    rf"(?: ?({_CCY}|倍|次|%|个?百分点|PCT|BPS?|个?基点|x(?! ?[0-9(])|{_COUNT}))?(?: ?/ ?({_COUNT}))?"
)
_TERM = re.compile(_LITERAL, re.I)
_EQUATION = re.compile(
    rf"(?<![\d.,+\-])(?P<a>{_LITERAL}) ?(?P<op>[*/×÷+x-]) ?(?P<b>{_LITERAL})"
    rf" ?(?P<eq>[=≈]) ?(?P<c>{_LITERAL})(?![0-9a-z%]|\.\d|,\d)", re.I,
)
_CORRECTION = re.compile(
    r"[ ”’\"'，,；;。]{0,4}"
    rf"(?:现已|现|已)?(?:更正|修正|改正)(?:为|成|至) ?(?P<revised>{_LITERAL})"
    r"(?=$| ?[。！？?!，,；;]|\.(?!\d))", re.I,
)
_RETRACTED = re.compile(r"(?<!未)(?<!不)(?<!没有)(?:撤回|撤销|废止|作废|弃用)")
_ADOPTED = re.compile(r"采用|采纳|沿用|改为|改用|更正为|修订为|修正为")
_RETAINED = re.compile(r"(?:仍然?|继续)(?:使用|计入|用于|按|沿用|采纳|采用)")
_DISOWNED = re.compile(
    r"(?:(?:未|不|不予|不再|拒绝|没有)(?:采纳|采用|沿用|使用|纳入|计入)|(?:明确|已经?)(?:撤回|撤销|作废|弃用))"
    r"(?:(?:该|此|这|上述|前述)个?(?:式子?|等式|算式|数值|数据|结果|数字|结论|口径))?$"
)
_OPERATOR = str.maketrans("xX*/", "×××÷")
_SENTENCE_END = re.compile(r"[。！？!?；;]|\.(?!\d)")
_FX_CONTEXT = re.compile(r"汇率|折合|换算")
_DECLARED_SIZE = re.compile(rf"(?:单位[：:]? *|[（(])(万亿|百万|千万|亿|万|千)(?:{_CCY})", re.I)
_PER_POINT = re.compile(r"每 *\d* *个? *百分点")
_SIGNS = str.maketrans("−－＋／＊＝％￥", "--+/*=%¥")


class _Amount(NamedTuple):
    value: Decimal
    step: Decimal  # One unit of the last printed decimal place.
    currency: Optional[str]
    kind: str
    scale: int
    per: Optional[str]
    explicit_unit: bool  # Suffix, e.g. 元 or 股. A currency prefix may precede a shorthand amount.


def _read_amount(token: str) -> Optional[_Amount]:
    sign, prefix, whole, fraction, size, suffix, per = _TERM.fullmatch(token).groups()
    prefix, suffix = (prefix or "").upper(), (suffix or "").upper()
    if (prefix and suffix and _CURRENCY[prefix] != _CURRENCY.get(suffix)) or (size and suffix in _RATES):
        return None
    currency = _CURRENCY.get(prefix or suffix)
    kind = "price" if per else "money" if currency else suffix
    if suffix in _RATES or suffix in ("倍", "次", "X"):
        kind = "ratio"
    scale = _SIZE[size or ""]
    step = Decimal(scale).scaleb(-len(fraction or "")) / _RATES.get(suffix, 1)
    value = Decimal(sign + whole.replace(",", "") + (fraction or "")) * step
    return _Amount(value, step, currency, kind, scale, per, bool(suffix or per))


def _calculate(a: _Amount, op: str, b: _Amount, c: _Amount, scales: set) -> Optional[Decimal]:
    if len({t.currency for t in (a, b, c) if t.currency}) > 1:
        return None
    x, y = a.value, b.value
    u, v, w = a.kind, b.kind, c.kind
    # Non-financial quantities require a complete, matching price denominator.
    if any(t.kind in _ITEMS or t.per in _ITEMS for t in (a, b, c)):
        if op in "+-" and u == v == w and u in _ITEMS:
            return x + y if op == "+" else x - y
        if op in "×*xX" and w in _ITEMS:
            qty, count = (a, b) if u == w else (b, a)
            if qty.kind == w and count.kind in ("", "ratio") and count.scale == 1:
                return x * y
        if op in "×*xX" and w == "money":
            qty, price = (a, b) if u in _ITEMS else (b, a)
            if qty.kind in _ITEMS and price.currency and price.per == qty.kind:
                return x * y
        if op in "/÷" and y and u == "money" and v in _ITEMS and c.currency and c.per == v:
            return x / y
        return None
    result_scale_only = c.scale != 1 and a.scale == b.scale == 1
    if op in "+-":
        if len({t for t in (u, v, w) if t}) > 1:
            return None
        if "ratio" in (u, v, w) and not all((u, v, w)):
            return None
        result = x + y if op == "+" else x - y
        # 12 + 3 = 15 亿元. A common scale on the sum applies to both inputs.
        if result_scale_only:
            # 5,000 元 + 5,000 元 = 1 万元. An explicit input unit takes precedence.
            if a.explicit_unit and b.explicit_unit:
                return result
            if a.explicit_unit != b.explicit_unit:
                return None
            # Bare numbers can also be base units, or e.g. millions in a statement.
            if any(abs(result * scale - c.value) <= c.step / 2 for scale in scales | {1}):
                return None
            return result * c.scale
        if any(t.scale != 1 for t in (a, b, c)) and any(t.scale == 1 and not t.kind for t in (a, b, c)):
            return None
        return result
    # A scale printed only on the result of a product/quotient is ambiguous.
    if result_scale_only and "股" not in (u, v):
        return None
    if op in "×*xX":
        if (a.scale != 1 or b.scale != 1) and not (w or c.scale != 1):
            return None
        tangible = {t for t in (u, v) if t and t != "ratio"}
        if u == v and u in tangible:
            return None
        if w == "ratio" and tangible:
            return None
        if len(tangible) == 2 and ("股" not in tangible or w not in ("money", "")):
            return None
        return x * y
    if not y:
        return None
    if a.scale != b.scale and c.scale == 1 and any(not t.kind and t.scale == 1 for t in (a, b)):
        return None
    if v == "股" and u != "股" and w not in ("money", "price", ""):
        return None
    if u and u == v and w not in ("ratio", ""):
        return None
    if not u and not v and w in ("price", "money"):
        if any(abs(x / y * scale - c.value) <= c.step / 2 for scale in scales):
            return None
    return x / y


def _is_fragment(line: str, match: re.Match) -> bool:
    left = line[max(0, match.start() - 18):match.start()].rstrip()
    right = line[match.end():match.end() + 8].lstrip()
    operators = "+-–—*/÷×xX^~～·➕"
    if left and left[-1] in operators + "[$¥_":
        return True
    if left.endswith(("(", "（")) and not right.startswith(")" if left[-1] == "(" else "）"):
        return True
    if right and right[0] in operators + "%十百千万亿天周月年":
        return True
    if right and (right[0].isdigit() or re.match(r"[(（] ?[0-9]", right)):
        return True
    # Avoid scientific notation, FY24/25 and labelled terms of weighted sums.
    if re.search(r"\d[eE]$|[Ff][Yy]$|[+*/÷×-] ?[\u4e00-\u9fff]{1,6}$", left):
        return True
    if match["a"].strip().startswith(("+", "-")) and left and left[-1] not in ":：;；，。|=≈":
        if match["a"][1] == " " or left[-1].isdigit() or left[-1] in "%万亿股元倍":
            return True
    return False


def _equations(line: str):
    # FX caveats in a neighbouring sentence do not invalidate independent arithmetic.
    if "PEG" in line:
        return
    segments = _SENTENCE_END.split(line) if _FX_CONTEXT.search(line) else (line,)
    for segment in segments:
        if _FX_CONTEXT.search(segment):
            continue
        for match in _EQUATION.finditer(segment):
            if not _is_fragment(segment, match):
                yield match


def _corrected_result(m: re.Match, a: _Amount, b: _Amount) -> Optional[_Amount]:
    adjacent = _CORRECTION.match(m.string, m.end())
    if adjacent:
        return _read_amount(adjacent["revised"])
    # A substitution must concern the same calculation, not an unrelated equation.
    prefix = _SENTENCE_END.split(m.string[max(0, m.start() - 24):m.start()])[-1]
    if not _RETRACTED.search(prefix + m.string[m.end():m.end() + 48]):
        return None
    new = _EQUATION.search(m.string, m.end(), m.end() + 192)
    if not new or _is_fragment(m.string, new):
        return None
    bridge = m.string[m.end():new.start()]
    if _RETAINED.search(bridge) or not _RETRACTED.search(prefix + bridge):
        return None
    if new["op"].translate(_OPERATOR) != m["op"].translate(_OPERATOR):
        return None
    if _read_amount(new["a"]) == a and _read_amount(new["b"]) == b:
        return _read_amount(new["c"])
    return None


def _explicitly_disowned(m: re.Match) -> bool:
    # The rejection must attach to this expression, not another figure in the line.
    prefix = m.string[max(0, m.start() - 24):m.start()].rstrip(' “"‘：:')
    tail = m.string[m.end():m.end() + 72].lstrip(' ”"’。，,；;')
    sentence = _SENTENCE_END.split(tail, maxsplit=1)[0]
    if _RETAINED.search(sentence):
        return False
    clause = re.split(r"[，,]", sentence, maxsplit=1)[0]
    if _DISOWNED.search(clause):
        return not _ADOPTED.search(sentence[len(clause):])
    if _ADOPTED.search(sentence):
        return False
    if _DISOWNED.search(prefix):
        return True
    return bool(re.search(r"(?:有误|错误|不正确).{0,16}已经?(?:剔除|排除)", sentence))


def check_r_d01_explicit_math(text: str) -> Dict[str, Any]:
    """Flag independently checkable one-step equations with >=15% error after rounding."""
    findings = []
    lines = strip_fenced_blocks(text).splitlines()
    scales = None
    for lineno, original in enumerate(lines, 1):
        if not any(ch in original for ch in "=＝≈"):
            continue
        line = _strip_inline_code(original).replace("**", "")
        # Strip only Markdown list markers before normalizing mathematical signs.
        line = re.sub(r"^[-*+] +", "", " ".join(line.split())).translate(_SIGNS)
        for m in _equations(line):
            a, b, c = (_read_amount(m[key]) for key in "abc")
            if not (a and b and c):
                continue
            if "%" in m.group() and lineno > 1 and _PER_POINT.search(lines[lineno - 2]):
                continue
            if scales is None:
                scales = {_SIZE[magnitude] for magnitude in _DECLARED_SIZE.findall(text)}
            expected = _calculate(a, m["op"], b, c, scales)
            if expected is None:
                continue
            diff = abs(expected - c.value)
            scale = max(abs(expected), abs(c.value))
            if diff <= c.step / 2 or diff < scale * Decimal("0.15"):
                continue
            # The replacement must still recompute correctly, to its printed precision.
            revised = _corrected_result(m, a, b)
            if revised:
                value = _calculate(a, m["op"], b, revised, scales)
                if value is not None and abs(value - revised.value) <= revised.step / 2:
                    continue
            elif _explicitly_disowned(m):
                continue
            findings.append({"line": lineno, "quote": m.group().strip(),
                             "reason": f"显式算式偏差 {100 * diff / scale:.1f}%，请核对正负号、单位和数量级"})
            if len(findings) == 3:
                break
        if len(findings) == 3:
            break
    return {"id": "R-D01", "status": "FAIL" if findings else "PASS", "findings": findings}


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
