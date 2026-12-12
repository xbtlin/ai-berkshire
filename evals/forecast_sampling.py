"""Six development-only questions per round, frozen using FY2014 inputs alone."""

# High-margin consumer brand with divergent product lines, then
# a smaller, loss-making medical device firm (numeric only). Retain this order.
ANCHORS = ("I01", "1093557")

# Four rotating questions per round. Each row includes a loss and a cyclical
# exposure. Construction repeats once to fill the 24th rotating slot.
ROTATION = (
    ("H01", "H03", "H05", "1276520"),
    ("I03", "788965", "874238", "1065280"),
    ("H07", "1334036", "I14", "1410636"),
    ("H09", "1315257", "1498710", "I11"),
    ("I13", "875320", "1060391", "H11"),
    ("I05", "1393311", "I08", "874238"),
)


def select(rows, round_id):
    """Return an ordered qid -> row mapping. Round 7 starts the same cycle."""
    from forecast_panel import _key

    if type(round_id) is not int or round_id < 1:
        raise ValueError("轮次须为正整数")
    if not isinstance(rows, dict) or len(rows) not in (25, 50):
        raise ValueError("快测需要完整的 25 家开发组或 50 家主样本")
    dev = {qid: r for qid, r in rows.items() if r["split"] == "dev"}
    firms = set(ANCHORS).union(*ROTATION)
    if len(dev) != 25 or any(
        r["year"] != 2014 or r["firm"] not in firms or qid != _key(r["firm"], 2014)
        for qid, r in dev.items()
    ):
        raise ValueError("快测开发组身份、财年或分组与冻结版本不符")
    chosen = ANCHORS + ROTATION[(round_id - 1) % len(ROTATION)]
    return {qid: dev[qid] for qid in (_key(firm, 2014) for firm in chosen)}
