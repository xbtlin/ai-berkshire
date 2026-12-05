# -*- coding: utf-8 -*-
"""腾讯 2036 集团合并模型：把八份底稿的分部推演合并成集团口径的四情景。

口径：人民币亿元，除特别注明。经营盈利为 IFRS 口径（重列定义：不含利息收入与投资收益），
分部经营盈利 = 分部毛利 − 按收入占比分摊的集团经营开支（销售及市场推广 + 一般及行政），
再按集团实际经营盈利做一次等比校准（校准系数见 CAL）。
全部为推演，不是预测。运行：python3 09-集团合并模型.py
"""
from decimal import Decimal as D, getcontext
getcontext().prec = 28

# ---------------------------------------------------------------- 2026E 基线
# 事实来源：腾讯 2025 年报、1Q26/2Q26/3Q26 业绩公告（收入）；毛利率来自各季业绩演示。
# 推断：4Q26E = 4Q25 × (1 + 假设同比)。
SEG26 = {                      # 收入, 毛利率, 来源/假设
    "本土游戏":   (D("1823"), D("0.72"), "9M26 1,403 + 4Q26E 419.5（4Q25 381.4 × 1.10）"),
    "国际游戏":   (D("763"),  D("0.72"), "9M26 563 + 4Q26E 201.5（4Q25 212.1 × 0.95）"),
    "社交网络":   (D("1265"), D("0.45"), "9M26 962 + 4Q26E 303.2（4Q25 306.3 × 0.99）"),
    "营销服务":   (D("1721"), D("0.54"), "9M26 1,247.85 + 4Q26E 472.8（4Q25 411.16 × 1.15）"),
    "金融科技服务": (D("1852"), D("0.51"), "04 底稿 6.1 节反解（FBS 2,501 − 企业服务 649）"),
    "企业服务":   (D("649"),  D("0.51"), "04 底稿 6.1 节（FBS 2,501 − 金融科技 1,852）"),
    "其他":       (D("93"),   D("0.00"), "9M26 71.18 + 4Q26E 22"),
}
OPEX_RATIO_26 = D("0.249")     # 2026E 经营开支/收入：9M26 (35,356+116,685)/608,579 = 24.98%，4Q 取同值
GROUP_OP_26 = D("2540")        # 9M26 实际 1,937.98 + 4Q26E 约 600（取 3Q26 的 591.47）

def baseline_2026():
    rev = sum(v[0] for v in SEG26.values())
    gp = sum(v[0] * v[1] for v in SEG26.values())
    opex = rev * OPEX_RATIO_26
    op_bottom = gp - opex
    cal = GROUP_OP_26 / op_bottom
    rows = []
    for k, (r, gm, src) in SEG26.items():
        op_raw = r * gm - r * OPEX_RATIO_26
        rows.append((k, r, gm, op_raw, op_raw * cal, op_raw * cal / r, src))
    return rev, gp, opex, op_bottom, cal, rows

# ---------------------------------------------------------------- 2036 四情景
# 分部收入：游戏取 03 底稿 §5.3；FBS 拆两层取 04 底稿 §6.3；社交网络与营销服务由本模型推演
# （社交网络 = 存量订阅/虚拟道具 + 小游戏平台服务费；营销服务 = 广告池子 × 腾讯份额）。
# 分部经营利润率：游戏在 03 底稿基础上统一减去约 3pp（03 用 Non-IFRS 口径且未扣未分摊费用）。
SCEN = {
    "乐观": dict(p=D("0.20"),
        rev={"本土游戏": D("2666"), "国际游戏": D("2530"), "社交网络": D("1770"),
             "营销服务": D("5300"), "金融科技服务": D("3317"), "企业服务": D("3219"), "其他": D("150")},
        mar={"本土游戏": D("0.52"), "国际游戏": D("0.52"), "社交网络": D("0.26"),
             "营销服务": D("0.40"), "金融科技服务": D("0.35"), "企业服务": D("0.20"), "其他": D("0")},
        interest=D("150"), tax=D("0.16"), minority=D("0.025"),
        shares=D("78.20"), pe=D("13"), fx=D("0.82"),
        port_hold=D("293.09"), port_real=D("266.55"),
        note="微信成为 Agent 的身份与支付层；AI 变现跑通；广告池子 3.3 倍且腾讯份额升到 22%"),
    "中性": dict(p=D("0.50"),
        rev={"本土游戏": D("1950"), "国际游戏": D("1500"), "社交网络": D("1425"),
             "营销服务": D("3400"), "金融科技服务": D("2489"), "企业服务": D("1874"), "其他": D("120")},
        mar={"本土游戏": D("0.47"), "国际游戏": D("0.47"), "社交网络": D("0.22"),
             "营销服务": D("0.31"), "金融科技服务": D("0.30"), "企业服务": D("0.12"), "其他": D("0")},
        interest=D("0"), tax=D("0.18"), minority=D("0.025"),
        shares=D("86.38"), pe=D("10"), fx=D("0.85"),
        port_hold=D("160.01"), port_real=D("130.54"),
        note="入口守住但溢价被削薄；AI 主要是效率提升；注意力总量 1.2—1.3 倍"),
    "悲观": dict(p=D("0.20"),
        rev={"本土游戏": D("1459"), "国际游戏": D("900"), "社交网络": D("1100"),
             "营销服务": D("1850"), "金融科技服务": D("1592"), "企业服务": D("1015"), "其他": D("100")},
        mar={"本土游戏": D("0.42"), "国际游戏": D("0.42"), "社交网络": D("0.18"),
             "营销服务": D("0.22"), "金融科技服务": D("0.24"), "企业服务": D("0.05"), "其他": D("0")},
        interest=D("-150"), tax=D("0.22"), minority=D("0.025"),
        shares=D("93.65"), pe=D("7"), fx=D("0.90"),
        port_hold=D("70.25"), port_real=D("49.49"),
        note="入口被 Agent 分流、AI 只剩成本、消费零增长、税负上移"),
    "尾部": dict(p=D("0.10"),
        rev={"本土游戏": D("1300"), "国际游戏": D("700"), "社交网络": D("800"),
             "营销服务": D("1300"), "金融科技服务": D("1400"), "企业服务": D("900"), "其他": D("80")},
        mar={"本土游戏": D("0.38"), "国际游戏": D("0.38"), "社交网络": D("0.15"),
             "营销服务": D("0.18"), "金融科技服务": D("0.22"), "企业服务": D("0.03"), "其他": D("0")},
        interest=D("-200"), tax=D("0.23"), minority=D("0.025"),
        shares=D("93.65"), pe=D("6"), fx=D("0.90"),
        port_hold=D("70.25"), port_real=D("49.49"),
        note="关系链或游戏被新形态替代，或出口管制升级到实体清单；对应 08 底稿 10%—22% 的整体替代区间下沿"),
}

PRICE_HKD = D("341.80")        # 2026-12-03 收盘
SHARES_NOW = D("90.926")       # 亿股（2026-10-31 月报表）
FX_NOW = D("0.8502")           # HKD/CNY
PORT_NOW_HKD = D("116.75")     # 投资组合每股（上市公允价值 + 非上市账面），05 底稿 F.1
NETDEBT_NOW_HKD = D("-1.77")   # 净债务 137 亿元折每股

def scenario(name, s):
    rev = sum(s["rev"].values())
    op = sum(s["rev"][k] * s["mar"][k] for k in s["rev"])
    pretax = op + s["interest"]
    net = pretax * (D("1") - s["tax"])
    attr = net * (D("1") - s["minority"])
    eps = attr / s["shares"]
    main_hkd = eps * s["pe"] / s["fx"]
    total_hold = main_hkd + s["port_hold"]
    total_real = main_hkd + s["port_real"]
    cagr_rev = (float(rev) / float(sum(v[0] for v in SEG26.values()))) ** 0.1 - 1
    cagr_total = (float(total_hold) / float(PRICE_HKD)) ** 0.1 - 1
    return dict(name=name, rev=rev, op=op, opm=op / rev, pretax=pretax, net=net, attr=attr,
                eps=eps, main_hkd=main_hkd, total_hold=total_hold, total_real=total_real,
                cagr_rev=cagr_rev, cagr_total=cagr_total, p=s["p"], pe=s["pe"], fx=s["fx"],
                shares=s["shares"], port_hold=s["port_hold"], port_real=s["port_real"], note=s["note"])

def money(x, nd=0):
    return f"{x:,.{nd}f}"

def main():
    rev26, gp26, opex26, opb26, cal, rows = baseline_2026()
    print("=" * 100)
    print("一、2026E 基线（人民币亿元）")
    print("=" * 100)
    print(f"{'分部':<12}{'收入':>10}{'毛利率':>9}{'分摊后OP':>11}{'校准后OP':>11}{'OP率':>8}")
    for k, r, gm, raw, op, m, src in rows:
        print(f"{k:<12}{money(r):>10}{gm*100:>8.1f}%{money(raw):>11}{money(op):>11}{m*100:>7.1f}%")
    print(f"{'合计':<12}{money(rev26):>10}{gp26/rev26*100:>8.1f}%{money(opb26):>11}{money(GROUP_OP_26):>11}{GROUP_OP_26/rev26*100:>7.1f}%")
    print(f"校准系数 CAL = {cal:.4f}（把分摊法合计 {money(opb26)} 校准到集团实际 {money(GROUP_OP_26)}）")

    # 2026E 主营归母（剔除投资收益与分占联营）
    interest26, tax26, min26 = D("35"), D("0.165"), D("0.025")
    pretax26 = GROUP_OP_26 + interest26
    attr26 = pretax26 * (D("1") - tax26) * (D("1") - min26)
    eps26 = attr26 / SHARES_NOW
    eps26_hkd = eps26 / FX_NOW
    ex_port = PRICE_HKD - PORT_NOW_HKD - NETDEBT_NOW_HKD
    print()
    print(f"2026E 经营盈利 {money(GROUP_OP_26)} + 利息净额 {money(interest26)} = 税前 {money(pretax26)}")
    print(f"2026E 主营归母（剔投资收益）= {money(attr26)}；每股 {eps26:.2f} 元 = {eps26_hkd:.2f} 港元")
    print(f"当前股价 {PRICE_HKD} − 投资组合每股 {PORT_NOW_HKD} − 净债务每股 {NETDEBT_NOW_HKD} "
          f"= 主营每股 {ex_port:.2f} 港元 → 主营 PE(2026E) = {ex_port/eps26_hkd:.2f}x")
    print(f"（对照：01 底稿 PE(TTM) IFRS 11.20x / Non-IFRS 9.88x；扣投资组合后 7.43x / 6.55x）")

    print()
    print("=" * 100)
    print("二、2036 四情景（人民币亿元；每股为港元）")
    print("=" * 100)
    res = [scenario(n, s) for n, s in SCEN.items()]
    for r in res:
        print(f"\n【{r['name']}】概率 {r['p']*100:.0f}%｜{r['note']}")
        print(f"  收入 {money(r['rev'])}（2026E 的 {float(r['rev'])/float(rev26):.2f} 倍，十年年化 {r['cagr_rev']*100:+.1f}%）"
              f"｜经营盈利 {money(r['op'])}（OP 率 {r['opm']*100:.1f}%）")
        for k in SCEN[r["name"]]["rev"]:
            rv, mv = SCEN[r["name"]]["rev"][k], SCEN[r["name"]]["mar"][k]
            print(f"    {k:<12}收入 {money(rv):>7}  OP 率 {mv*100:>5.1f}%  OP {money(rv*mv):>7}")
        print(f"  税前 {money(r['pretax'])} → 归母 {money(r['attr'])}（税率 {SCEN[r['name']]['tax']*100:.0f}%）"
              f"｜每股 {r['eps']:.2f} 元")
        print(f"  主营每股 {r['main_hkd']:.2f} 港元（PE {r['pe']:.0f}x，股本 {r['shares']} 亿股，HKD/CNY {r['fx']}）")
        print(f"  + 投资组合（持有法）{r['port_hold']:.2f} = 合计 {r['total_hold']:.2f} 港元"
              f"（相对现价 {float(r['total_hold'])/float(PRICE_HKD)-1:+.0%}，十年年化 {r['cagr_total']*100:+.1f}%）")
        print(f"  + 投资组合（变现法）{r['port_real']:.2f} = 合计 {r['total_real']:.2f} 港元"
              f"（相对现价 {float(r['total_real'])/float(PRICE_HKD)-1:+.0%}）")

    print()
    print("=" * 100)
    print("三、概率加权（推断概率：乐观 20% / 中性 50% / 悲观 20% / 尾部 10%）")
    print("=" * 100)
    ev_hold = sum(r["total_hold"] * r["p"] for r in res)
    ev_real = sum(r["total_real"] * r["p"] for r in res)
    ev_attr = sum(r["attr"] * r["p"] for r in res)
    print(f"期望合计每股（持有法）= {ev_hold:.2f} 港元，相对现价 {float(ev_hold)/float(PRICE_HKD)-1:+.0%}，"
          f"十年年化 {((float(ev_hold)/float(PRICE_HKD))**0.1-1)*100:+.1f}%")
    print(f"期望合计每股（变现法）= {ev_real:.2f} 港元，相对现价 {float(ev_real)/float(PRICE_HKD)-1:+.0%}，"
          f"十年年化 {((float(ev_real)/float(PRICE_HKD))**0.1-1)*100:+.1f}%")
    print(f"期望 2036 主营归母 = {money(ev_attr)} 亿元（2026E {money(attr26)}，年化 "
          f"{((float(ev_attr)/float(attr26))**0.1-1)*100:+.1f}%）")
    for r in res:
        print(f"  {r['name']:<4} 概率 {r['p']*100:>3.0f}%  合计 {r['total_hold']:>8.2f} 港元  "
              f"贡献 {r['total_hold']*r['p']:>7.2f} 港元")

    print()
    print("=" * 100)
    print("四、敏感性一：主营 PE × 情景（合计每股，港元，持有法组合）")
    print("=" * 100)
    pes = [D("6"), D("8"), D("10"), D("12"), D("14")]
    print(f"{'情景':<6}" + "".join(f"{'PE '+str(p)+'x':>12}" for p in pes))
    for r in res:
        s = SCEN[r["name"]]
        line = f"{r['name']:<6}"
        for p in pes:
            v = r["eps"] * p / s["fx"] + s["port_hold"]
            line += f"{v:>12.0f}"
        print(line)

    print()
    print("=" * 100)
    print("五、敏感性二：新 AI 产品净损益不收敛（维持 600 亿元/年亏损）的增量影响")
    print("=" * 100)
    for r in res:
        if r["name"] in ("中性", "乐观"):
            drag = D("600") * (D("1") - SCEN[r["name"]]["tax"]) * (D("1") - SCEN[r["name"]]["minority"])
            eps_d = drag / SCEN[r["name"]]["shares"]
            hk = eps_d * SCEN[r["name"]]["pe"] / SCEN[r["name"]]["fx"]
            print(f"  {r['name']}：若 AI 净亏损维持 600 亿/年且分部利润率未反映，归母 −{money(drag)}、"
                  f"每股 −{eps_d:.2f} 元、合计每股 −{hk:.2f} 港元（{r['total_hold']:.0f} → {r['total_hold']-hk:.0f}）")

    print()
    print("=" * 100)
    print("六、口径与已知局限")
    print("=" * 100)
    for line in [
        "1. 腾讯不披露分部经营利润。分部 OP = 分部毛利 − 按收入占比分摊的集团经营开支，再整体校准到集团实际经营盈利。",
        "2. 2026E 的 4Q26 为推断（各分部按 4Q25 × 假设同比），不是事实。",
        "3. 游戏分部利润率在 03 底稿（44.5%/50.0%/54.5%，Non-IFRS 口径）基础上统一减约 3pp，与本模型的 IFRS 口径对齐。",
        "4. 投资相关收益（投资收益 + 分占联营）不计入主营归母，改以投资组合 2036 年价值单列，避免重复计算。",
        "5. 社交网络 2036 = 存量订阅/虚拟道具 + 小游戏平台服务费；小游戏平台费与广告（03 底稿 167/325/612 亿）不计入游戏收入。",
        "6. 2031—2036 没有任何可核的外部依据（07 底稿），后五年纯属外推。",
        "7. 情景概率是推断，不是统计结果。",
    ]:
        print(line)

if __name__ == "__main__":
    main()
