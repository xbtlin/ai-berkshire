# -*- coding: utf-8 -*-
"""腾讯 2036 集团合并模型（深度审查修订版）：将各业务分部推演、十年现金流守恒与投资组合合为集团四情景。

口径与方法论：
1. 货币单位：人民币亿元，除特别注明。
2. 经营盈利为 IFRS 口径（2023 年重列定义：不含利息收入与投资相关收益，已扣除股份酬金 SBC）。
3. 腾讯不披露分部经营利润：2026E 分部 OP = 分部毛利 − 按收入占比分摊的集团经营开支，
   再等比校准至集团 2026E 实际经营盈利（2,540 亿元）。金融科技与企业服务拆分为不同毛利率
   （56% / 37%，加权 51.1% 对齐披露口径），避免高估云业务基期利润率。
4. 单一情景统一汇率：港元挂钩美元，因此每情景内国际游戏外币折算、主营估值折算与投资组合折算
   共用同一套 HKD/CNY（及同比例 USD/CNY）汇率，消除原模型同情景汇率打架问题。
5. 十年现金流守恒与无重复估值：
   - 主营估值严格基于无杠杆主营 NOPAT × PE（不把利息混入主营 PE）。
   - 2027–2036 十年累计主营 NOPAT × 股东净自由现金流转换率（已隐含中和 SBC 增发）= 十年累计股东净 FCF，
     全额分配至「现金股息 + 净股份回购（驱动 2036 股本）+ 期末净现金/（净债务）变动」。
   - 2036 每股股权价值 = 主营（NOPAT × PE）+ 2036 期末净现金/（净债务）+ 2036 投资组合价值。
   - 同步计算逐年现金股息与期末价值的十年真实内部收益率（IRR）及目标 IRR 对应的入场价格锚。

全部为情景推演，不是预测。运行：python3 腾讯十年后-注意力算力与入口-20261204-合并模型.py
"""
from decimal import Decimal as D, getcontext

getcontext().prec = 28

# ---------------------------------------------------------------- 估值基准（事实）
PRICE_HKD = D("341.80")         # 2026-12-03 收盘（Yahoo Finance / 东方财富交叉核对）
SHARES_NOW = D("90.90558139")   # 亿股（9,090,558,139 股，港交所 2026 年 11 月月报表，2026-12-04 呈交）
FX_NOW = D("0.8502")            # HKD/CNY 基准（2026-12-04 早盘：USD/CNY 6.6605 ÷ USD/HKD 7.8337）

LISTED0 = D("5054")             # 2026-09-30 上市投资公允价值（应占基准，3Q26 业绩公告）
UNLISTED0 = D("3972")           # 2026-09-30 非上市投资账面值（3Q26 业绩公告）
PORT0 = LISTED0 + UNLISTED0     # 9,026 亿元
NET_DEBT0 = D("137.02")         # 2026-09-30 净债务 13,702 百万元（3Q26 业绩公告）

# 审慎折价口径下的当前投资组合估值：上市扣 15% 流动性与税费折价，非上市扣 35% 流动性与减值折价
PORT_CONS0 = LISTED0 * D("0.85") + UNLISTED0 * D("0.65")

# ---------------------------------------------------------------- 2026E 基线
# 事实来源：腾讯 2025 年报、1Q26/2Q26/3Q26 业绩公告与业绩演示；4Q26E 按 4Q25 × 假设同比推算。
SEG26 = {                       # 收入, 毛利率假设, 来源/说明
    "本土游戏":     (D("1823"), D("0.72"), "9M26 1,403 + 4Q26E 420（4Q25 382 × 1.10）"),
    "国际游戏":     (D("763"),  D("0.72"), "9M26 563 + 4Q26E 200（4Q25 211 × 0.95）"),
    "社交网络":     (D("1265"), D("0.45"), "9M26 962 + 4Q26E 303（4Q25 306 × 0.99）"),
    "营销服务":     (D("1721"), D("0.54"), "9M26 1,248 + 4Q26E 473（4Q25 411.16 × 1.15）"),
    "金融科技服务": (D("1852"), D("0.56"), "FBS 2,501 拆分（FT 56% / BS 37%，加权 51.1% 对齐披露）"),
    "企业服务":     (D("649"),  D("0.37"), "云+企微+小店技术费；校准后 OP 率 11.8% 匹配 2025 云经调 OP 50 亿"),
    "其他":         (D("93"),   D("0.00"), "9M26 71.18 + 4Q26E 22"),
}
OPEX_RATIO_26 = D("0.2498")     # 9M26 实际经营开支/收入 = (35,356+116,685)/608,579 = 24.983%
GROUP_OP_26 = D("2540")         # 9M26 IFRS OP 1,937.98 + 4Q26E 约 602（对照 3Q26 591.47）
NEW_AI_LOSS_26 = D("500")       # 9M26 新 AI 产品拖累 345 亿（Q1 88 / Q2 105 / Q3 152），全年约 500 亿
TAX_26 = D("0.165")
MINORITY_26 = D("0.025")


def baseline_2026():
    rev = sum(v[0] for v in SEG26.values())
    gp = sum(v[0] * v[1] for v in SEG26.values())
    opex = rev * OPEX_RATIO_26
    op_bottom = gp - opex
    cal = GROUP_OP_26 / op_bottom
    rows = []
    for k, (r, gm, src) in SEG26.items():
        op_raw = r * gm - r * OPEX_RATIO_26
        op_cal = op_raw * cal
        rows.append((k, r, gm, op_raw, op_cal, op_cal / r, src))
    nopat = GROUP_OP_26 * (D("1") - TAX_26) * (D("1") - MINORITY_26)
    return rev, gp, opex, op_bottom, cal, rows, nopat


# ---------------------------------------------------------------- 2036 四情景参数
# 说明：
# - 国际游戏以 2026 基准汇率下的外币收入规模给定，再按情景汇率 (fx / FX_NOW) 一致换算为人民币。
# - owner_fcf_conv 为 2027–2036 十年累计「股东净自由现金流 / 主营 NOPAT」（已扣除 SBC 回购中和、
#   资本开支、媒体内容、租赁负债及营运资金/算力预付款净消耗）。
#   历史对照：2021–2025 腾讯官方 FCF/IFRS 主营 NOPAT 为 93%–129%（扣除 SBC 中和后约 80%–95%），
#   9M2026 因算力资本开支与预付款暴增骤降至 -16.6%。
SCEN = {
    "乐观": dict(
        p=D("0.20"), fx=D("0.82"), pe=D("13"),
        rev={"本土游戏": D("2666"), "国际游戏_基准外币": D("2300"), "社交网络": D("1770"),
             "营销服务": D("5300"), "金融科技服务": D("3317"), "企业服务": D("3219"), "其他": D("150")},
        mar={"本土游戏": D("0.52"), "国际游戏": D("0.52"), "社交网络": D("0.26"),
             "营销服务": D("0.40"), "金融科技服务": D("0.35"), "企业服务": D("0.20"), "其他": D("0")},
        tax=D("0.16"), minority=D("0.025"),
        owner_fcf_conv=D("0.70"), div_payout=D("0.22"), net_bb_share=D("0.70"),
        port_l_cagr=D("0.08"), port_u_cagr=D("0.08"), port_u_real=D("1.00"),
        port_disc=D("0.08"), port_tax=D("0.03"),
        note="微信成为 Agent 身份与支付层；AI 变现跑通；算力开支 2028 后回落并由云收入消化",
    ),
    "中性": dict(
        p=D("0.50"), fx=D("0.85"), pe=D("10"),
        rev={"本土游戏": D("1950"), "国际游戏_基准外币": D("1500"), "社交网络": D("1425"),
             "营销服务": D("3400"), "金融科技服务": D("2489"), "企业服务": D("1874"), "其他": D("120")},
        mar={"本土游戏": D("0.47"), "国际游戏": D("0.47"), "社交网络": D("0.22"),
             "营销服务": D("0.31"), "金融科技服务": D("0.30"), "企业服务": D("0.12"), "其他": D("0")},
        tax=D("0.18"), minority=D("0.025"),
        owner_fcf_conv=D("0.50"), div_payout=D("0.20"), net_bb_share=D("0.70"),
        port_l_cagr=D("0.04"), port_u_cagr=D("0.03"), port_u_real=D("0.80"),
        port_disc=D("0.15"), port_tax=D("0.07"),
        note="入口守住但溢价削薄；AI 主要提效广告与游戏；2026–2028 算力高峰后资本开支中枢高于历史",
    ),
    "悲观": dict(
        p=D("0.20"), fx=D("0.90"), pe=D("7"),
        rev={"本土游戏": D("1459"), "国际游戏_基准外币": D("1000"), "社交网络": D("1100"),
             "营销服务": D("1850"), "金融科技服务": D("1592"), "企业服务": D("1015"), "其他": D("100")},
        mar={"本土游戏": D("0.42"), "国际游戏": D("0.42"), "社交网络": D("0.18"),
             "营销服务": D("0.22"), "金融科技服务": D("0.24"), "企业服务": D("0.05"), "其他": D("0")},
        tax=D("0.22"), minority=D("0.025"),
        owner_fcf_conv=D("0.20"), div_payout=D("0.18"), net_bb_share=D("0.00"),
        port_l_cagr=D("-0.02"), port_u_cagr=D("-0.03"), port_u_real=D("0.50"),
        port_disc=D("0.25"), port_tax=D("0.10"),
        note="入口被分流、AI 沦为纯防御性算力成本、消费停滞、税负上移、回购停摆",
    ),
    "尾部": dict(
        p=D("0.10"), fx=D("0.90"), pe=D("6"),
        rev={"本土游戏": D("1300"), "国际游戏_基准外币": D("700"), "社交网络": D("800"),
             "营销服务": D("1300"), "金融科技服务": D("1400"), "企业服务": D("900"), "其他": D("80")},
        mar={"本土游戏": D("0.38"), "国际游戏": D("0.38"), "社交网络": D("0.15"),
             "营销服务": D("0.18"), "金融科技服务": D("0.22"), "企业服务": D("0.03"), "其他": D("0")},
        tax=D("0.23"), minority=D("0.025"),
        owner_fcf_conv=D("0.00"), div_payout=D("0.10"), net_bb_share=D("0.00"),
        port_l_cagr=D("-0.05"), port_u_cagr=D("-0.05"), port_u_real=D("0.35"),
        port_disc=D("0.30"), port_tax=D("0.10"),
        note="关系链/游戏遭替代或出口管制升级至实体清单；被迫高成本国产替代且投资组合承压",
    ),
}


def solve_irr(cfs):
    lo, hi = -0.5, 0.5
    for _ in range(90):
        mid = (lo + hi) / 2
        npv = sum(c / ((1 + mid) ** t) for t, c in enumerate(cfs))
        if npv > 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def eval_scenario(name, s, rev26, nopat26, override_fcf_conv=None, extra_ai_op_drag=D("0"), override_pe=None):
    fc = override_fcf_conv if override_fcf_conv is not None else s["owner_fcf_conv"]
    pe = override_pe if override_pe is not None else s["pe"]

    rev_seg = {}
    for k, v in s["rev"].items():
        if k == "国际游戏_基准外币":
            rev_seg["国际游戏"] = (v * (s["fx"] / FX_NOW)).quantize(D("1"))
        else:
            rev_seg[k] = v

    rev = sum(rev_seg.values())
    op_seg = {k: rev_seg[k] * s["mar"][k] for k in rev_seg}
    op = sum(op_seg.values()) - extra_ai_op_drag
    nopat = op * (D("1") - s["tax"]) * (D("1") - s["minority"])

    # 2027–2036 十年主营 NOPAT 几何路径与现金流守恒
    g_nopat = (float(nopat) / float(nopat26)) ** 0.1 - 1
    ann_nopat = [nopat26 * D(str((1 + g_nopat) ** t)) for t in range(1, 11)]
    cum_nopat = sum(ann_nopat)
    cum_fcf = cum_nopat * fc
    cum_div = cum_nopat * s["div_payout"]
    resid_fcf = cum_fcf - cum_div
    net_bb_cash = max(D("0"), resid_fcf * s["net_bb_share"])
    end_net_cash = -NET_DEBT0 + (resid_fcf - net_bb_cash)

    # 2036 投资组合（人民币，再以同情景 fx 折算港元）
    l36 = LISTED0 * (D("1") + s["port_l_cagr"]) ** 10
    u36 = UNLISTED0 * (D("1") + s["port_u_cagr"]) ** 10 * s["port_u_real"]
    port_hold_rmb = l36 + u36
    port_after_disc = l36 * (D("1") - s["port_disc"]) + u36 * (D("1") - s["port_disc"] * D("0.5"))
    port_real_rmb = port_after_disc * (D("1") - s["port_tax"])

    # 2036 股权总价值（人民币）
    main_val_rmb = nopat * pe
    eq_hold_rmb = main_val_rmb + end_net_cash + port_hold_rmb
    eq_real_rmb = main_val_rmb + end_net_cash + port_real_rmb

    # 不动点迭代求解净回购后的 2036 股本（回购均价取 2026 与 2036 每股人民币价值的几何均值）
    sh = SHARES_NOW
    for _ in range(20):
        px36_rmb = max(D("50"), eq_hold_rmb / sh)
        avg_px_rmb = D(str((float(PRICE_HKD * FX_NOW) * float(px36_rmb)) ** 0.5))
        net_bb_sh = net_bb_cash / avg_px_rmb
        sh = SHARES_NOW - net_bb_sh

    eps_nopat = nopat / sh
    main_hkd = main_val_rmb / sh / s["fx"]
    nc_hkd = end_net_cash / sh / s["fx"]
    port_hold_hkd = port_hold_rmb / sh / s["fx"]
    port_real_hkd = port_real_rmb / sh / s["fx"]
    total_hold = main_hkd + nc_hkd + port_hold_hkd
    total_real = main_hkd + nc_hkd + port_real_hkd

    # 逐年每股股息与真实 IRR（持有法 & 变现法）
    cfs_hold = [-float(PRICE_HKD)]
    cfs_real = [-float(PRICE_HKD)]
    cum_div_hkd = 0.0
    for t in range(1, 11):
        sh_t = float(SHARES_NOW) + (float(sh) - float(SHARES_NOW)) * (t / 10.0)
        fx_t = float(FX_NOW) + (float(s["fx"]) - float(FX_NOW)) * (t / 10.0)
        div_t_hkd = float(ann_nopat[t - 1] * s["div_payout"]) / sh_t / fx_t
        cum_div_hkd += div_t_hkd
        cfs_hold.append(div_t_hkd + (float(total_hold) if t == 10 else 0.0))
        cfs_real.append(div_t_hkd + (float(total_real) if t == 10 else 0.0))

    cagr_rev = (float(rev) / float(rev26)) ** 0.1 - 1
    cagr_nopat = (float(nopat) / float(nopat26)) ** 0.1 - 1
    cagr_price_hold = (float(total_hold) / float(PRICE_HKD)) ** 0.1 - 1
    cagr_price_real = (float(total_real) / float(PRICE_HKD)) ** 0.1 - 1
    irr_hold = solve_irr(cfs_hold)
    irr_real = solve_irr(cfs_real)

    return dict(
        name=name, p=s["p"], fx=s["fx"], pe=pe, fcf_conv=fc, note=s["note"],
        rev_seg=rev_seg, op_seg=op_seg, rev=rev, op=op, opm=op / rev, nopat=nopat,
        cagr_rev=cagr_rev, cagr_nopat=cagr_nopat,
        cum_nopat=cum_nopat, cum_fcf=cum_fcf, cum_div=cum_div,
        net_bb_cash=net_bb_cash, end_net_cash=end_net_cash, shares=sh,
        eps_nopat=eps_nopat, main_hkd=main_hkd, nc_hkd=nc_hkd,
        port_hold_rmb=port_hold_rmb, port_real_rmb=port_real_rmb,
        port_hold_hkd=port_hold_hkd, port_real_hkd=port_real_hkd,
        total_hold=total_hold, total_real=total_real,
        cum_div_hkd=cum_div_hkd, cfs_hold=cfs_hold, cfs_real=cfs_real,
        cagr_price_hold=cagr_price_hold, cagr_price_real=cagr_price_real,
        irr_hold=irr_hold, irr_real=irr_real,
    )


def money(x, nd=0):
    return f"{x:,.{nd}f}"


def main():
    rev26, gp26, opex26, opb26, cal, rows, nopat26 = baseline_2026()
    mktcap_hkd = PRICE_HKD * SHARES_NOW
    mktcap_rmb = mktcap_hkd * FX_NOW
    port_now_hkd = PORT0 / SHARES_NOW / FX_NOW
    port_cons_hkd = PORT_CONS0 / SHARES_NOW / FX_NOW
    net_debt_now_hkd = NET_DEBT0 / SHARES_NOW / FX_NOW
    main_now_hkd = PRICE_HKD + net_debt_now_hkd - port_now_hkd
    main_cons_hkd = PRICE_HKD + net_debt_now_hkd - port_cons_hkd
    eps26_nopat = nopat26 / SHARES_NOW
    eps26_nopat_hkd = eps26_nopat / FX_NOW

    print("=" * 104)
    print("一、2026E 基线与当前隐含估值（人民币亿元；每股除注明外为港元）")
    print("=" * 104)
    print(f"{'分部':<12}{'收入':>10}{'毛利率':>9}{'分摊后OP':>11}{'校准后OP':>11}{'OP率':>8}")
    for k, r, gm, raw, op, m, src in rows:
        print(f"{k:<12}{money(r):>10}{gm*100:>8.1f}%{money(raw):>11}{money(op):>11}{m*100:>7.1f}%")
    print(f"{'合计':<12}{money(rev26):>10}{gp26/rev26*100:>8.1f}%{money(opb26):>11}{money(GROUP_OP_26):>11}{GROUP_OP_26/rev26*100:>7.1f}%")
    print(f"校准系数 CAL = {cal:.4f}（将分摊法合计 {money(opb26)} 校准至集团 IFRS 经营盈利 {money(GROUP_OP_26)}）")
    print(f"其中：2026E 剔除新 AI 产品核心 IFRS 经营盈利 ≈ {money(GROUP_OP_26 + NEW_AI_LOSS_26)} 亿元（OP 率 {(GROUP_OP_26 + NEW_AI_LOSS_26)/rev26*100:.1f}%）"
          f" − 新 AI 产品亏损约 {money(NEW_AI_LOSS_26)} 亿元（−{NEW_AI_LOSS_26/rev26*100:.1f}%）= {money(GROUP_OP_26)} 亿元（{GROUP_OP_26/rev26*100:.1f}%）")
    print()
    print(f"总股本（2026-11-30 月报表）= {SHARES_NOW:.6f} 亿股｜股价（2026-12-03 收盘）= {PRICE_HKD} 港元｜HKD/CNY = {FX_NOW}")
    print(f"总市值 = {mktcap_hkd/10000:.4f} 万亿港元 ≈ {mktcap_rmb/10000:.4f} 万亿元人民币")
    print(f"2026E 无杠杆主营 NOPAT（剔投资与利息）= {money(nopat26)} 亿元；每股 {eps26_nopat:.2f} 元 = {eps26_nopat_hkd:.2f} 港元")
    print(f"口径 A（组合按面值 9,026 亿全额扣除）：股价 {PRICE_HKD} + 净债务 {net_debt_now_hkd:.2f} − 组合 {port_now_hkd:.2f} "
          f"= 主营每股 {main_now_hkd:.2f} 港元 → 2026E 主营 PE = {main_now_hkd/eps26_nopat_hkd:.2f}x")
    print(f"口径 B（组合审慎折价：上市85%/非上市65% = {money(PORT_CONS0)} 亿）：股价 {PRICE_HKD} + 净债务 {net_debt_now_hkd:.2f} − 组合 {port_cons_hkd:.2f} "
          f"= 主营每股 {main_cons_hkd:.2f} 港元 → 2026E 主营 PE = {main_cons_hkd/eps26_nopat_hkd:.2f}x")
    ttm_ifrs_ni, ttm_nonifrs_ni = D("2359.87"), D("2675.33")
    ev_ex_port_rmb = mktcap_rmb + NET_DEBT0 - PORT0
    print(f"（对照历史 TTM：IFRS PE {mktcap_rmb/ttm_ifrs_ni:.2f}x / Non-IFRS PE {mktcap_rmb/ttm_nonifrs_ni:.2f}x；"
          f"全额扣组合并加净债务后 IFRS {ev_ex_port_rmb/ttm_ifrs_ni:.2f}x / Non-IFRS {ev_ex_port_rmb/ttm_nonifrs_ni:.2f}x）")

    print()
    print("=" * 104)
    print("二、2036 四情景推演（统一情景汇率 + 十年现金流守恒）")
    print("=" * 104)
    res = [eval_scenario(n, s, rev26, nopat26) for n, s in SCEN.items()]
    for r in res:
        s = SCEN[r["name"]]
        print(f"\n【{r['name']}】概率 {r['p']*100:.0f}%｜HKD/CNY {r['fx']}｜主营 PE {r['pe']}x｜10 年股东净 FCF 转换率 {r['fcf_conv']*100:.0f}%")
        print(f"  假设：{r['note']}")
        print(f"  2036 收入 {money(r['rev'])}（2026E 的 {float(r['rev'])/float(rev26):.2f} 倍，年化 {r['cagr_rev']*100:+.1f}%）"
              f"｜IFRS OP {money(r['op'])}（{r['opm']*100:.1f}%）｜主营 NOPAT {money(r['nopat'])}（2026E 的 {float(r['nopat'])/float(nopat26):.2f} 倍，年化 {r['cagr_nopat']*100:+.1f}%）")
        for k in r["rev_seg"]:
            rv, mv, opk = r["rev_seg"][k], s["mar"][k], r["op_seg"][k]
            print(f"    {k:<12}收入 {money(rv):>7}  OP 率 {mv*100:>5.1f}%  OP {money(opk):>7}")
        print(f"  十年现金流守恒（2027–2036 累计，亿元）：主营 NOPAT {money(r['cum_nopat'])} × {r['fcf_conv']*100:.0f}% = 股东净 FCF {money(r['cum_fcf'])}")
        print(f"    → 现金股息 {money(r['cum_div'])}（派息率 {s['div_payout']*100:.0f}%）+ 净股份回购 {money(r['net_bb_cash'])} + 净现金变动 {money(r['end_net_cash'] + NET_DEBT0)}"
              f" → 2036 期末净现金 {r['end_net_cash']:+,.0f} 亿｜期末股本 {r['shares']:.2f} 亿股")
        print(f"  2036 每股拆分（持有法，港元）：主营 {r['main_hkd']:.1f} + 净现金 {r['nc_hkd']:+.1f} + 投资组合 {r['port_hold_hkd']:.1f}"
              f" = 合计 {r['total_hold']:.1f} 港元（相对现价 {float(r['total_hold'])/float(PRICE_HKD)-1:+.0%}，股价年化 {r['cagr_price_hold']*100:+.1f}%）")
        print(f"  2036 每股拆分（变现法，港元）：投资组合 {r['port_real_hkd']:.1f} → 合计 {r['total_real']:.1f} 港元"
              f"（相对现价 {float(r['total_real'])/float(PRICE_HKD)-1:+.0%}，股价年化 {r['cagr_price_real']*100:+.1f}%）")
        print(f"  十年累计每股股息 {r['cum_div_hkd']:.1f} 港元 → 含股息真实 IRR：持有法 {r['irr_hold']*100:+.1f}% ｜ 变现法 {r['irr_real']*100:+.1f}%")

    print()
    print("=" * 104)
    print("三、概率加权与目标回报对应的入场价格锚（推断概率：乐观 20% / 中性 50% / 悲观 20% / 尾部 10%）")
    print("=" * 104)
    ev_hold = sum(r["total_hold"] * r["p"] for r in res)
    ev_real = sum(r["total_real"] * r["p"] for r in res)
    ev_nopat = sum(r["nopat"] * r["p"] for r in res)
    ev_cfs_hold = [-float(PRICE_HKD)] + [sum(r["cfs_hold"][t] * float(r["p"]) for r in res) for t in range(1, 11)]
    ev_cfs_real = [-float(PRICE_HKD)] + [sum(r["cfs_real"][t] * float(r["p"]) for r in res) for t in range(1, 11)]
    ev_irr_hold = solve_irr(ev_cfs_hold)
    ev_irr_real = solve_irr(ev_cfs_real)

    print(f"期望 2036 主营 NOPAT = {money(ev_nopat)} 亿元（2026E {money(nopat26)}，年化 {((float(ev_nopat)/float(nopat26))**0.1-1)*100:+.1f}%）")
    print(f"期望合计每股（持有法）= {ev_hold:.1f} 港元（相对现价 {float(ev_hold)/float(PRICE_HKD)-1:+.0%}，股价年化 {((float(ev_hold)/float(PRICE_HKD))**0.1-1)*100:+.1f}%，含股息 IRR {ev_irr_hold*100:+.1f}%）")
    print(f"期望合计每股（变现法）= {ev_real:.1f} 港元（相对现价 {float(ev_real)/float(PRICE_HKD)-1:+.0%}，股价年化 {((float(ev_real)/float(PRICE_HKD))**0.1-1)*100:+.1f}%，含股息 IRR {ev_irr_real*100:+.1f}%）")
    print("\n按目标十年含股息年化回报（IRR）倒推入场价格锚（港元）：")
    neu = [r for r in res if r["name"] == "中性"][0]
    print(f"{'目标含股息IRR':<14}{'中性(持有法)':>14}{'中性(变现法)':>14}{'期望(持有法)':>14}{'期望(变现法)':>14}")
    for target in [0.08, 0.10, 0.12, 0.15]:
        pv_nh = sum(neu["cfs_hold"][t] / ((1 + target) ** t) for t in range(1, 11))
        pv_nr = sum(neu["cfs_real"][t] / ((1 + target) ** t) for t in range(1, 11))
        pv_eh = sum(ev_cfs_hold[t] / ((1 + target) ** t) for t in range(1, 11))
        pv_er = sum(ev_cfs_real[t] / ((1 + target) ** t) for t in range(1, 11))
        print(f"{target*100:>12.0f}%{pv_nh:>14.0f}{pv_nr:>14.0f}{pv_eh:>14.0f}{pv_er:>14.0f}")

    print()
    print("=" * 104)
    print("四、敏感性一：主营 PE × 情景（2036 合计每股港元，持有法组合）")
    print("=" * 104)
    pes = [D("6"), D("8"), D("10"), D("12"), D("14")]
    print(f"{'情景':<6}" + "".join(f"{'PE '+str(p)+'x':>12}" for p in pes))
    for n, s in SCEN.items():
        line = f"{n:<6}"
        for p in pes:
            rr = eval_scenario(n, s, rev26, nopat26, override_pe=p)
            line += f"{rr['total_hold']:>12.0f}"
        print(line)

    print()
    print("=" * 104)
    print("五、敏感性二：算力开支强度——中性情景 10 年股东净 FCF 转换率（检验「算力开支决定自由现金流」）")
    print("=" * 104)
    print(f"{'FCF转换率':>10}{'10Y净FCF':>11}{'净回购额':>11}{'2036净现金':>12}{'2036股本':>10}{'合计(持有法)':>14}{'含股息IRR':>11}")
    for fc in [D("0.10"), D("0.30"), D("0.50"), D("0.70"), D("0.85")]:
        rr = eval_scenario("中性", SCEN["中性"], rev26, nopat26, override_fcf_conv=fc)
        print(f"{fc*100:>9.0f}%{money(rr['cum_fcf']):>11}{money(rr['net_bb_cash']):>11}"
              f"{rr['end_net_cash']:>+12,.0f}{rr['shares']:>9.2f}亿{rr['total_hold']:>14.0f}{rr['irr_hold']*100:>10.1f}%")

    print()
    print("=" * 104)
    print("六、敏感性三：新 AI 产品额外净失血（在分部利润率之外再扣 300 / 600 亿元/年，含十年 FCF 传导）")
    print("=" * 104)
    print("说明：2026E 剔除新 AI 产品核心 IFRS OP 率约 37.2%，而 2036 中性 OP 率 31.0% 已比之低 6.2pp")
    print("（吸收云占比上升 ~1.5pp + 常态化 AI 折旧与研发 ~4.7pp/约 600 亿/年）。下表测算在此之外再额外失血的压力：")
    for n in ("乐观", "中性"):
        base_r = [r for r in res if r["name"] == n][0]
        for drag in (D("300"), D("600")):
            rr = eval_scenario(n, SCEN[n], rev26, nopat26, extra_ai_op_drag=drag)
            print(f"  {n}（额外扣 {drag} 亿/年 OP，OP 率降至 {rr['opm']*100:.1f}%）："
                  f"合计每股 {base_r['total_hold']:.0f} → {rr['total_hold']:.0f} 港元（{rr['total_hold']-base_r['total_hold']:+.0f} 港元），"
                  f"含股息 IRR {base_r['irr_hold']*100:.1f}% → {rr['irr_hold']*100:.1f}%")


if __name__ == "__main__":
    main()
