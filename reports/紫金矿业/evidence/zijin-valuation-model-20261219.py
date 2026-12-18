#!/usr/bin/env python3
"""
紫金矿业（601899.SH / 02899.HK）自底向上分金属量价盈利模型与估值敏感性脚本
基准日：2026-12-19（收盘价取 2026-12-18：A 股 25.04 元 / H 股 25.04 港元，HKD/CNY = 0.8558）
所有财务基线均对齐 2025 年报、2026 半年报、2026 三季报及港交所 2026-12-17 翌日披露报表。
"""

from decimal import Decimal


def sim_year(
    name: str,
    fx: float,
    cu_usd: float,
    au_usd: float,
    li_cny_t: float,
    cu_consol_kt: float,
    cu_kamoa_eq_kt: float,
    au_t: float,
    li_kt: float,
    cu_cost_cny_t: float,
    au_cost_cny_g: float,
    li_cost_cny_t: float,
    kamoa_full_cost_usd: float,
    other_gp_b: float,
    royalty_tax_rate_of_gp: float,
    fixed_opex_b: float,
    eff_tax: float,
    minority_share: float,
    shares_basic_b: float = 265.95398241,
    shares_diluted_b: float = 274.53030145,
):
    """按分金属量价-成本-税金费用-联营收益-少数股东损益桥梁推算归母净利润（亿元）。"""
    # 实测实现价系数（由 2026 年前三季度财报分产品售价与 LBMA/LME 均价校准）：
    # 黄金 0.985（金锭+金精矿加权），铜 0.970（铜精矿+电积铜+电解铜加权），锂 0.850（锂盐不含税+锂精矿折当量加权）
    au_real = (au_usd * fx / 31.1035) * 0.985
    cu_real = (cu_usd * fx) * 0.970
    li_real = li_cny_t * 0.850

    gp_au = au_t * (au_real - au_cost_cny_g) / 100.0
    gp_cu = cu_consol_kt * 1000.0 * (cu_real - cu_cost_cny_t) / 1e8
    gp_li = li_kt * 1000.0 * (li_real - li_cost_cny_t) / 1e8
    gp_tot = gp_au + gp_cu + gp_li + other_gp_b

    # 税金及附加（随毛利/资源价联动）+ 管理/销售/研发/财务费用净额
    opex_and_tax = gp_tot * royalty_tax_rate_of_gp + fixed_opex_b

    # 非并表核心联营收益：卡莫阿-卡库拉权益铜（按 32% 刚果金综合有效税率）+ 玉龙铜业等其他联营 12 亿元
    kamoa_ni_b = max(
        0.0,
        cu_kamoa_eq_kt * 1000.0 * (cu_usd * 0.970 - kamoa_full_cost_usd) * fx * (1.0 - 0.32) / 1e8,
    )
    other_assoc_b = 12.0

    ebt = gp_tot - opex_and_tax + kamoa_ni_b + other_assoc_b
    ni_consol = ebt * (1.0 - eff_tax)
    ni_parent = ni_consol * (1.0 - minority_share)

    mine_rev = (
        (au_t * au_real / 100.0)
        + (cu_consol_kt * 1000.0 * cu_real / 1e8)
        + (li_kt * 1000.0 * li_real / 1e8)
        + other_gp_b / 0.55
    )
    est_rev = mine_rev + 1850.0  # 冶炼加工与贸易抵销后稳态营收约 1,850 亿元

    print(f"[{name}]")
    print(
        f"  金属价格: LME铜=${cu_usd:,.0f}/吨(实现¥{cu_real:,.0f}/吨), "
        f"金=${au_usd:,.0f}/盎司(实现¥{au_real:,.0f}/克), 碳酸锂=¥{li_cny_t/1e4:.1f}万/吨"
    )
    print(
        f"  销量口径: 铜合计={cu_consol_kt+cu_kamoa_eq_kt:.0f}千吨"
        f"(并表{cu_consol_kt:.0f}+卡莫阿权益{cu_kamoa_eq_kt:.0f}), 金={au_t:.0f}吨, 锂={li_kt:.0f}千吨"
    )
    print(
        f"  毛利拆分: 金={gp_au:.1f} + 铜={gp_cu:.1f} + 锂={gp_li:.1f} "
        f"+ 银锌钼硫酸等={other_gp_b:.1f} => 合计={gp_tot:.1f}亿元"
    )
    print(
        f"  利润桥梁: 税费={opex_and_tax:.1f}, 联营={kamoa_ni_b+other_assoc_b:.1f}, "
        f"利润总额={ebt:.1f}, 合并净利={ni_consol:.1f}, "
        f"少数股东({minority_share*100:.1f}%)={ni_consol*minority_share:.1f}"
    )
    print(
        f"  ==> 归母净利润 = {ni_parent:.2f} 亿元 | 基本EPS={ni_parent/shares_basic_b:.3f}元 "
        f"| 稀释EPS={ni_parent/shares_diluted_b:.3f}元 | 估算总营收={est_rev:.0f}亿元"
    )
    return ni_parent, est_rev


def main():
    shares_total = Decimal("26595398241")
    shares_a = Decimal("20606393140")
    shares_h = Decimal("5989005101")
    shares_diluted = shares_total + Decimal("836031904") + Decimal("21600000")
    price_a = Decimal("25.04")
    price_h = Decimal("25.04")
    fx_hkd_cny = Decimal("0.8558")

    mcap_a = float(price_a * shares_total / Decimal("1e8"))
    mcap_h_cny = float(price_h * shares_total * fx_hkd_cny / Decimal("1e8"))
    mcap_ah_sum = float((price_a * shares_a + price_h * shares_h * fx_hkd_cny) / Decimal("1e8"))

    print("========================================================================")
    print("一、股本、市值与 TTM 基线核对（2026-12-18 收盘）")
    print("========================================================================")
    print(f"法定总股本: {int(shares_total):,} 股（A股 {int(shares_a):,} + H股 {int(shares_h):,}）")
    print(f"完全稀释股本: {int(shares_diluted):,} 股（含 2024 CB 8.36亿股 + 2023 期权 0.22亿股，稀释 +3.225%）")
    print(f"A股统一口径总市值: {mcap_a:.2f} 亿元 | H股统一口径折人民币: {mcap_h_cny:.2f} 亿元 | A+H分市场加总: {mcap_ah_sum:.2f} 亿元")
    print(f"H股相对A股折价: {(float(price_h*fx_hkd_cny/price_a)-1)*100:.2f}%（A/H溢价 +{(float(price_a/(price_h*fx_hkd_cny))-1)*100:.2f}%）")

    print("\n========================================================================")
    print("二、模型校准（2026 前三季度年化扣非实际 = 744.57 亿元）与现价静态年化")
    print("========================================================================")
    sim_year(
        "校准_2026前三季年化",
        fx=6.81, cu_usd=12950, au_usd=4450, li_cny_t=135000,
        cu_consol_kt=940, cu_kamoa_eq_kt=113, au_t=89, li_kt=84,
        cu_cost_cny_t=28054, au_cost_cny_g=298.5, li_cost_cny_t=33000, kamoa_full_cost_usd=7200,
        other_gp_b=260.0, royalty_tax_rate_of_gp=0.10, fixed_opex_b=135.0, eff_tax=0.215, minority_share=0.218,
    )
    p_spot, _ = sim_year(
        "即期现货年化_2026年12月18日现价",
        fx=6.71, cu_usd=11900, au_usd=3700, li_cny_t=90000,
        cu_consol_kt=980, cu_kamoa_eq_kt=128, au_t=100, li_kt=110,
        cu_cost_cny_t=29500, au_cost_cny_g=315.0, li_cost_cny_t=38000, kamoa_full_cost_usd=7500,
        other_gp_b=220.0, royalty_tax_rate_of_gp=0.10, fixed_opex_b=145.0, eff_tax=0.215, minority_share=0.230,
    )
    print(f"  => 现价静态 PE: A股统一口径 {mcap_a/p_spot:.2f}x | H股统一口径 {mcap_h_cny/p_spot:.2f}x")

    print("\n========================================================================")
    print("三、三年期（2029E）自底向上三情景测算（对比 TTM 归母净利润 714.39 亿元）")
    print("========================================================================")
    p29_bull, _ = sim_year(
        "2029_乐观情景",
        fx=6.80, cu_usd=13500, au_usd=4300, li_cny_t=115000,
        cu_consol_kt=1300, cu_kamoa_eq_kt=200, au_t=130, li_kt=240,
        cu_cost_cny_t=31500, au_cost_cny_g=350.0, li_cost_cny_t=42000, kamoa_full_cost_usd=5800,
        other_gp_b=270.0, royalty_tax_rate_of_gp=0.105, fixed_opex_b=175.0, eff_tax=0.22, minority_share=0.245,
    )
    p29_base, _ = sim_year(
        "2029_中性情景",
        fx=6.80, cu_usd=11000, au_usd=3500, li_cny_t=90000,
        cu_consol_kt=1200, cu_kamoa_eq_kt=175, au_t=118, li_kt=200,
        cu_cost_cny_t=31000, au_cost_cny_g=340.0, li_cost_cny_t=40000, kamoa_full_cost_usd=6200,
        other_gp_b=230.0, royalty_tax_rate_of_gp=0.105, fixed_opex_b=170.0, eff_tax=0.22, minority_share=0.245,
    )
    p29_bear, _ = sim_year(
        "2029_悲观情景",
        fx=6.80, cu_usd=8500, au_usd=2600, li_cny_t=65000,
        cu_consol_kt=1080, cu_kamoa_eq_kt=130, au_t=102, li_kt=140,
        cu_cost_cny_t=30000, au_cost_cny_g=330.0, li_cost_cny_t=38000, kamoa_full_cost_usd=6800,
        other_gp_b=175.0, royalty_tax_rate_of_gp=0.10, fixed_opex_b=165.0, eff_tax=0.22, minority_share=0.255,
    )
    ttm_np = 714.3938
    for lbl, p in [("乐观", p29_bull), ("中性", p29_base), ("悲观", p29_bear)]:
        cagr = (p / ttm_np) ** (1.0 / 3.0) - 1.0
        print(f"  2029 {lbl}: 归母净利 {p:.2f} 亿元 => 相对 TTM 三年 CAGR = {cagr*100:+.2f}%")

    print("\n========================================================================")
    print("四、十年期（2036E）名义口径三情景测算（含 1.5%/年价格通胀与品位成本上行）")
    print("========================================================================")
    p36_bull, _ = sim_year(
        "2036_乐观情景",
        fx=6.80, cu_usd=16000, au_usd=5000, li_cny_t=125000,
        cu_consol_kt=1650, cu_kamoa_eq_kt=240, au_t=145, li_kt=320,
        cu_cost_cny_t=38000, au_cost_cny_g=425.0, li_cost_cny_t=48000, kamoa_full_cost_usd=6500,
        other_gp_b=330.0, royalty_tax_rate_of_gp=0.11, fixed_opex_b=235.0, eff_tax=0.23, minority_share=0.26,
    )
    p36_base, _ = sim_year(
        "2036_基准情景",
        fx=6.80, cu_usd=12800, au_usd=4050, li_cny_t=105000,
        cu_consol_kt=1480, cu_kamoa_eq_kt=200, au_t=128, li_kt=260,
        cu_cost_cny_t=37000, au_cost_cny_g=410.0, li_cost_cny_t=46000, kamoa_full_cost_usd=6800,
        other_gp_b=270.0, royalty_tax_rate_of_gp=0.11, fixed_opex_b=220.0, eff_tax=0.23, minority_share=0.26,
    )
    p36_bear, _ = sim_year(
        "2036_悲观情景_含主权加税与矿山事故",
        fx=6.80, cu_usd=9800, au_usd=3000, li_cny_t=75000,
        cu_consol_kt=1180, cu_kamoa_eq_kt=120, au_t=95, li_kt=160,
        cu_cost_cny_t=36500, au_cost_cny_g=405.0, li_cost_cny_t=45000, kamoa_full_cost_usd=7500,
        other_gp_b=195.0, royalty_tax_rate_of_gp=0.115, fixed_opex_b=210.0, eff_tax=0.26, minority_share=0.28,
    )

    print("\n========================================================================")
    print("五、反向 DCF 与入场价格安全边际表（r = 8.0%, ROIC = 14%, 概率 25%/55%/20%）")
    print("========================================================================")
    pe_bear = (1.0 - 0.005 / 0.14) / (0.08 - 0.005)
    pe_base = (1.0 - 0.015 / 0.14) / (0.08 - 0.015)
    pe_bull = (1.0 - 0.020 / 0.14) / (0.08 - 0.020)
    implied_p36_r8 = mcap_a * ((1.0 + 0.08 - 0.022) ** 10) / pe_base
    implied_p36_r10 = mcap_a * ((1.0 + 0.10 - 0.022) ** 10) / ((1.0 - 0.015 / 0.14) / (0.10 - 0.015))
    print(f"反向DCF(A股25.04元): 满足r=8.0%需2036年归母净利达到 {implied_p36_r8:.1f} 亿元；满足r=10.0%需 {implied_p36_r10:.1f} 亿元")

    exits = [p36_bear * pe_bear, p36_base * pe_base, p36_bull * pe_bull]
    probs = [0.25, 0.55, 0.20]
    sb = float(shares_total) / 1e8
    sd = float(shares_diluted) / 1e8
    tp_base_dil = (p29_base / sd) * 12.0
    tp_bear_dil = (p29_bear / sd) * 10.0

    print(f"\n{'A股价(元)':>9} {'H股等值(港)':>10} {'总市值(亿)':>10} {'即期PE':>8} {'股息率':>8} {'3年中性(稀)':>11} {'3年悲观(稀)':>11} {'10年期望IRR':>12}")
    for px in [16.0, 17.92, 18.0, 19.5, 20.52, 21.43, 23.0, 25.04, 28.0]:
        mc = px * sb
        dy = 0.80 / px
        payout = dy - 0.0099
        e_irr = sum(pr * ((ex / mc) ** 0.1 - 1.0 + payout) for ex, pr in zip(exits, probs))
        print(
            f"{px:9.2f} {px/0.8558:10.2f} {mc:10.1f} {mc/p_spot:7.2f}x {dy*100:7.2f}% "
            f"{(tp_base_dil/px-1)*100:+10.1f}% {(tp_bear_dil/px-1)*100:+10.1f}% {e_irr*100:+11.2f}%"
        )


if __name__ == "__main__":
    main()
