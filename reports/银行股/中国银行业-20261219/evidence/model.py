"""Run with Python 3.9+ (standard library). Monetary inputs in CNY unless stated."""
import csv
from datetime import date
from decimal import Decimal as D, getcontext
import json
from pathlib import Path
from statistics import mean, median

getcontext().prec = 35
base = Path(__file__).resolve().parent
inp = json.loads((base / "inputs.json").read_text())
c = inp["CNY"]
k, g = D(inp["discount_rate"]), D(inp["growth"])
asof = date.fromisoformat(inp["date"])
price, bps, mid = map(D, (c["price"], c["q3_bvps"], c["interim_26"]))
eps = D(c["eps_25"]) - D(c["eps_9m25"]) + D(c["eps_9m26"])
fy26 = D(c["eps_9m26"]) + D(c["eps_q4_assumption"])
div = fy26 * D(c["payout_26"])
b0 = bps + D(c["eps_q4_assumption"]) - div
t0 = D((date(2026, 12, 31) - asof).days) / 365
delays = [D((date.fromisoformat(c[key]) - date(2026, 12, 31)).days) / 365
          for key in ("first_payment", "second_payment")]


def pv(case="central", rate=k, growth=g, end_roe=None, shift=D(0), check_only=False):
    """Annual anniversaries after the stub. Separate Jan and July distributions."""
    a = inp["cases_pct"][case]
    returns = [D(r) / 100 + shift for r in a["roe"]]
    payouts = [D(p) / 100 for p in a["payout"]]
    tr = D(a["terminal_roe"]) / 100 + shift if end_roe is None else end_roe
    assert rate > growth >= 0 and tr > growth and len(returns) == len(payouts) == 10
    m = 1 + rate
    early = mid / m ** (t0 + delays[0]) + (div - mid) / m ** (t0 + delays[1])
    lag = mean(m ** (-d) for d in delays)
    book = b0
    explicit = D(0)
    ri = b0
    flows = []
    for n, (roe, share) in enumerate(zip(returns, payouts), start=1):
        profit = book * roe
        payment = profit * share
        df = m ** (-n)
        ri += (profit - rate * book) * df
        explicit += payment * df
        book += profit - payment
        flows.append(dict(year=2026+n, roe=roe, payout=share, EPS=profit, DPS=payment,
                          end_book_net_div=book, PV=payment * df * lag / m ** t0))
    terminal = book * (tr - growth) / (rate - growth) / m ** n
    ri += book * (tr - rate) / (rate - growth) / m ** n
    assert abs(ri - explicit - terminal) < D("1e-24")
    tv = terminal * lag / m ** t0
    fair = early + explicit * lag / m ** t0 + tv
    if check_only:
        return fair
    # Conditional sale at end 2031. Exit multiple applies to book after year-5 distributions.
    # Seller retains claims on delayed payments for FY2031 (economic ex-dividend sale).
    exits = {}
    for mult in ("0.65", "0.80", "0.91", "1.05"):
        def present(r):
            x = mid / (1+r) ** (t0+delays[0]) + (div-mid) / (1+r) ** (t0+delays[1])
            x += sum(f["DPS"] / 2 / (1+r) ** (t0+j+d)
                     for j, f in enumerate(flows[:5], start=1) for d in delays)
            return x + D(mult)*flows[4]["end_book_net_div"]/(1+r)**(t0+5)
        lo, hi = D("-.7"), D("1")
        assert present(lo) > price > present(hi)
        for _ in range(88):
            guess = (lo+hi)/2
            if present(guess) > price:
                lo = guess
            else:
                hi = guess
        exits[mult] = guess
    return dict(near=early, explicit=explicit*lag/m**t0, terminal=tv, value=fair,
                tv_share=tv/fair, terminal_payout=1-growth/tr,
                discount_to_value=1-price/fair, entry=fair*(1-D(inp["margin"])),
                exit_IRR=exits, forecast=flows)


def rank(data):
    return [sum(v < x for v in data) + D(1 + data.count(x))/2 for x in data]


def rho(xs, ys):
    u, v = rank(xs), rank(ys)
    x, y = mean(u), mean(v)
    return sum((a-x)*(b-y) for a,b in zip(u,v)) / (
        sum((a-x)**2 for a in u)*sum((b-y)**2 for b in v)).sqrt()


def rows(file):
    with (base / file).open(encoding="utf8") as fh:
        return list(csv.DictReader(fh))


def group(rr):
    def total(col):
        return sum(D(r[col]) for r in rr)
    def med(col):
        return median(D(r[col]) for r in rr)
    caps = sum(D(r["qq_CNY"])*D(r["shares_quote"]) for r in rr)
    equity = sum(D(r["BPS_26Q3_CNY"])*D(r["shares_quote"]) for r in rr)
    earnings = total("net_profit_parent_26M9_CNY")+total("net_profit_parent_25FY_CNY")-total("net_profit_parent_25M9_CNY")
    return dict(n=len(rr), PB=median(D(r["qq_CNY"])/D(r["BPS_26Q3_CNY"]) for r in rr),
                PB_pool=caps/equity, PE_parent=caps/earnings,
                roe=med("ROE_26M9_ann_pct"), npl=med("NPL_26Q3_pct"),
                coverage=med("coverage_26Q3_pct"), CET1=med("CET1_26Q3_pct"),
                revenue=total("op_revenue_26M9_CNY"), profit=total("net_profit_parent_26M9_CNY"),
                profit_yoy=100*(total("net_profit_parent_26M9_CNY")/total("net_profit_parent_25M9_CNY")-1),
                revenue_yoy=100*(total("op_revenue_26M9_CNY")/total("op_revenue_25M9_CNY")-1),
                profit_to_end_book_ttm_pct=earnings/equity*100)


def industry():
    banks = rows("peers.csv")
    assert len({r["code"] for r in banks}) == 42
    assert sum(bool(r["qq_HKD"]) for r in banks) == 15
    for r in banks:
        assert r["close_date"] == inp["date"] and D(r["qq_CNY"]) == D(r["sina_CNY"])
        assert not r["qq_HKD"] or D(r["qq_HKD"]) == D(r["sina_HKD"])
        assert abs(D(r["PB_close_BPS"])-D(r["qq_CNY"])/D(r["BPS_26Q3_CNY"])) < D(".000001")
    s = {"all": group(banks)}
    for name in sorted({r["group"] for r in banks}):
        s[name] = group([r for r in banks if r["group"] == name])
    for key in ("PB_close_BPS","qq_PB"):
        for small in (True, False):
            s[key+("_low" if small else "_rest")] = group(
                [r for r in banks if (D(r[key]) < D(".5")) == small])
    s["ROE_PB_rank"] = rho([D(r["ROE_26M9_ann_pct"]) for r in banks],
                           [D(r["PB_close_BPS"]) for r in banks])
    cyc = rows("cycle.csv")
    s["eight"] = {}
    joint = {r["name"] for r in banks if r["group"]=="股份行" and r["name"]!="浙商银行"}
    assert len(joint)==8
    for year in range(2018,2026):
        rr = [r for r in cyc if r["name"] in joint and int(r["year"])==year]
        assert len(rr)==8
        s["eight"][year] = dict(profit_100m=sum(D(r["profit_parent_CNY"]) for r in rr)/10**8,
                                roe_med=median(D(r["roe_pct"]) for r in rr))
    # 2018 not used for credit charges: mixed accounting standards.
    losses = rows("impairment.csv")
    s["bridge"] = {}
    for period in sorted({r["period"] for r in losses}):
        same = [r for r in losses if r["period"]==period]
        assert {r["name"] for r in same}==joint and len(same)==8
        totals = {key:sum(D(r[key]) for r in same) / 10**8
                  for key in ("pat_parent", "net_interest", "credit_loss", "pretax")}
        totals["before_credit"] = totals["pretax"] + totals["credit_loss"]
        if period.endswith("12-31"):
            assert s["eight"][int(period[:4])]["profit_100m"]==totals["pat_parent"]
        s["bridge"][period] = totals
    return s


def history():
    q = rows("quarter.csv")
    banks = sorted(q[:42],key=lambda r:-D(r["roe_25_pct"]))
    x = [D(r["roe_25_pct"]) for r in banks]
    ret = {}
    for p in ("","qfq_"):
        for tag, left, right in (("Q3","2026-06-30","2026-09-30"),("Q4TD","2026-09-30",inp["date"])):
            def change(r):
                return (D(r[p+right])/D(r[p+left])-1)*100
            y = list(map(change,banks))
            ret[p+tag] = dict(high=mean(y[:14]),mid=mean(y[14:28]),low=mean(y[28:]),rho=rho(x,y),
                              bank_index=change(q[42]),hs300=change(q[43]))
    series = rows("nav.csv")
    dates = [date.fromisoformat(r["date"]) for r in series]
    for code in ("001594","000051"):
        v = [D(r[code]) for r in series]
        split = dates.index(date(2023,12,29))
        years = D((dates[-1]-dates[0]).days)/D("365.25")
        ret[code] = dict(total=v[-1]/v[0]-1, cagr=(v[-1]/v[0])**(1/years)-1,
                         first=v[split]/v[0]-1, second=v[-1]/v[split]-1,
                         monthly_drawdown=min(a/max(v[:j])-1 for j,a in enumerate(v,start=1)))
    return ret


def main():
    ash, hsh = D(c["a_shares"]), D(c["h_shares"])
    hp = D(c["h_price_HKD"])*D(c["fx"])
    scenarios = {name:pv(name) for name in inp["cases_pct"]}
    grid = {str(r):{str(t):pv(rate=D(r)/100, end_roe=D(t)/100, check_only=True)
                    for t in (8,9,10,11,12)} for r in (9,10,11,12)}
    near = scenarios["central"]["near"]
    rev = (price-grid["10"]["10"])/(grid["10"]["11"]-grid["10"]["10"])+10
    dc = (price-near)/near
    base_results = dict(pb=price/bps, PE=price/eps, yield_25=D(c["div_25"])/price,
                        gross_cap_AH=price*ash+hp*hsh, proxy_cap_A=price*(ash+hsh), H_premium=hp/price-1,
                        b0=b0, eps=eps, required_terminal_roe_pct=rev,
                        simple_required_roe=g+(price/bps)*(k-g), dividend_only=near*(1+k)/(k-g),
                        required_dividend_growth=(dc*k-1)/(1+dc))
    result = dict(metrics=base_results, cases=scenarios, grid_pct=grid,
                  g_test={str(i):pv(growth=D(i)/100, check_only=True) for i in (2,3,4)},
                  roe_shift_pp={str(i):pv(shift=D(i)/100, check_only=True) for i in (-2,-1,0,1)},
                  industry=industry(), history=history())
    (base/"results.json").write_text(json.dumps(result,default=str,ensure_ascii=False,indent=2)+"\n",encoding="utf8")


if __name__ == "__main__":
    main()
