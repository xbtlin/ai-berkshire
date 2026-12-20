#!/usr/bin/env python3
"""Static English reading site for the India research (Nifty screens + company checklists).

    python3 tools/india_site.py [--out local/site_aib]

Content: reports/India-screens/*.md plus every company report referenced by a Checklist result
(local/stage2_results, via tools/checklist_result.py) and the Titan checklist. PDFs next to each report are copied.
All links are relative, so the folder can be served from any sub-path (e.g. /AIB/). No analytics, no external scripts.\nInternal site: every page is noindex and robots.txt disallows all; put the folder behind HTTP password protection when hosted.
Needs: pip install markdown
"""
from __future__ import annotations

import argparse
import html
import re
import shutil
import sys
from datetime import date
from pathlib import Path

import markdown

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "tools"))
import checklist_result  # noqa: E402

SITE_NAME = "AIB · India Value Research"
EXTRA_REPORTS = ["reports/Titan/Titan-checklist-20261220.md"]
ICON = {"PASS": "✅ Pass", "GREY": "❓ Grey", "FAIL": "❌ Fail"}

CSS = """
:root{--fg:#111;--mut:#555;--bg:#fafaf7;--card:#fff;--line:#ddd;--acc:#1a4fa0}
@media(prefers-color-scheme:dark){:root{--fg:#e8e8e8;--mut:#aaa;--bg:#15171a;--card:#1d2024;--line:#333;--acc:#7fb0ff}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:17px/1.6 -apple-system,"Segoe UI",Helvetica,Arial,sans-serif}
header.top{border-bottom:1px solid var(--line);background:var(--card)}
header.top div{max-width:1180px;margin:auto;padding:.7rem 1.2rem;display:flex;gap:1.2rem;flex-wrap:wrap;align-items:center}
header.top a{color:var(--fg);text-decoration:none}header.top .brand{font-weight:700;margin-right:auto}
main{max-width:1180px;margin:auto;padding:1.5rem 1.2rem 3rem}
a{color:var(--acc)}h1{font-size:1.9rem;line-height:1.25}h2{font-size:1.35rem;margin-top:2rem;border-bottom:1px solid var(--line);padding-bottom:.2rem}
.meta{color:var(--mut);font-size:.9rem}
table{border-collapse:collapse;width:100%;font-size:.88rem;margin:1rem 0;display:block;overflow-x:auto}
th,td{border:1px solid var(--line);padding:.35rem .5rem;vertical-align:top;text-align:left}th{background:var(--card)}
blockquote{border-left:4px solid var(--line);margin:1rem 0;padding:.2rem 1rem;color:var(--mut)}
code{font-size:.85em;background:var(--card);padding:0 .2em}pre{overflow-x:auto;background:var(--card);padding:.8rem}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:1rem;margin:1rem 0}
.card{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:1rem;color:var(--fg);text-decoration:none}
.card b{font-size:1.6rem;display:block}
input.q{width:100%;max-width:420px;padding:.5rem;font-size:1rem;border:1px solid var(--line);border-radius:6px;background:var(--card);color:var(--fg)}
.pdf{display:inline-block;margin:.5rem 0 1rem;padding:.3rem .8rem;border:1px solid var(--acc);border-radius:6px;text-decoration:none}
footer{max-width:1180px;margin:auto;padding:1.5rem 1.2rem;color:var(--mut);font-size:.85rem;border-top:1px solid var(--line)}
"""


def page(title: str, body: str, depth: int) -> str:
    r = "../" * depth
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="robots" content="noindex,nofollow,noarchive"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(title)} · {SITE_NAME}</title>
<link rel="stylesheet" href="{r}style.css"></head><body>
<header class="top"><div><a class="brand" href="{r}index.html">{SITE_NAME}</a>
<a href="{r}companies.html">Companies</a><a href="{r}index.html#reports">Index reports</a>
<a href="{r}about.html">About</a></div></header>
<main>{body}</main>
<footer>For research and learning only. Not investment advice. Figures are estimates where marked; check company filings before acting.
Method and tools: <a href="https://github.com/xbtlin/ai-berkshire">AI Berkshire</a> (MIT licence, © 2026 xbtlin), adapted for Indian markets.
Built {date.today():%d %b %Y}.</footer></body></html>"""


def md_to_html(md_text: str) -> str:
    out = markdown.markdown(md_text, extensions=["tables", "fenced_code", "sane_lists"])
    return re.sub(r'href="([^"#:]+)\.md(#[^"]*)?"', lambda m: f'href="{m.group(1)}.html{m.group(2) or ""}"', out)


def write(out: Path, rel: str, text: str) -> None:
    p = out / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")


def build(out: Path) -> dict:
    results, rejects = checklist_result.load_dir(REPO / "local" / "stage2_results", repo=REPO)
    sources = sorted({*(REPO / "reports" / "India-screens").glob("*.md"),
                      *(REPO / r["report"] for r in results.values()), *(REPO / p for p in EXTRA_REPORTS)})
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    write(out, "style.css", CSS)
    write(out, "robots.txt", "User-agent: *\nDisallow: /\n")   # internal site: keep it out of search engines
    for src in sources:
        rel = src.relative_to(REPO)
        depth = len(rel.parts) - 1
        text = src.read_text(encoding="utf-8")
        m = re.search(r"^#\s+(.+)$", text, re.M)
        title = m.group(1) if m else rel.stem
        pdf_link = ""
        pdf = src.with_suffix(".pdf")
        if pdf.exists():
            (out / rel.parent).mkdir(parents=True, exist_ok=True)
            shutil.copy2(pdf, out / rel.with_suffix(".pdf"))
            pdf_link = f'<a class="pdf" href="{pdf.name}">Download PDF</a>'
        write(out, str(rel.with_suffix(".html")), page(title, pdf_link + md_to_html(text), depth))

    order = {"PASS": 0, "GREY": 1, "FAIL": 2}
    rows = []
    for r in sorted(results.values(), key=lambda r: (order[r["verdict"]], r["symbol"])):
        st = r["stars"]
        entry = f"₹{r['entry_price']:,.0f} · {r['entry_basis']}" if r["entry_price"] else "n/a"
        pe = f"{r['pe_ttm']:.1f}x {r['pe_basis']}" if r["pe_ttm"] else "n/a"
        veto = "" if r["veto"] is None else f"{r['veto']['status']}: {html.escape(r['veto']['rule'])}"
        link = str(Path(r["report"]).with_suffix(".html"))
        tb = r["target_base"]
        tgt = f"₹{r['target_bear']:,.0f} / <b>₹{tb:,.0f}</b> / ₹{r['target_bull']:,.0f}" if tb else "n/a"
        rows.append(f"<tr><td><a href=\"{link}\">{r['symbol']}</a></td><td>{ICON[r['verdict']]}{' 🔍' if 'audit' in r else ''}</td>"
                    f"<td>{veto}</td><td>{' '.join(str(st[k]) for k in checklist_result.STAR_KEYS)}</td><td>{pe}</td>"
                    f"<td>{entry}</td><td>{tgt}</td><td>{html.escape(r['one_line'])}</td></tr>")
    table = ('<input class="q" id="q" placeholder="Filter: symbol, verdict or word…" oninput="f(this.value)">'
             "<table id=\"t\"><thead><tr><th>Symbol</th><th>Verdict</th><th>Veto</th><th>Stars*</th><th>PE</th>"
             "<th>Entry (est.)</th><th>3-yr target bear / base / bull (est.)</th><th>Why</th></tr></thead><tbody>" + "".join(rows) + "</tbody></table>"
             "<p class=\"meta\">*competence · business · moat · management · margin of safety (1–5). 🔍 = verdict independently audited. "
             "Entry = price for ~12%/yr in the base case. Targets are the report's 3-year share-price scenarios, ex-dividends.</p>"
             "<script>function f(q){q=q.toLowerCase();document.querySelectorAll('#t tbody tr').forEach("
             "function(r){r.style.display=r.textContent.toLowerCase().indexOf(q)<0?'none':''})}</script>")
    write(out, "companies.html", page("Companies", f"<h1>Company checklists ({len(results)})</h1>" + table, 0))

    n = {k: sum(r["verdict"] == k for r in results.values()) for k in order}
    def latest(prefix: str) -> str:
        found = sorted((REPO / "reports" / "India-screens").glob(f"{prefix}-*.md"))
        return f"reports/India-screens/{found[-1].stem}.html" if found else "#"
    screens = [(latest("nifty500-checklists"), "Nifty 500: full checklists, key findings"),
               (latest("nifty50-consolidated"), "Nifty 50: consolidated screen"),
               (latest("niftysmallcap100-consolidated"), "Nifty Smallcap 100: consolidated screen"),
               (latest("nifty500-screen"), "Nifty 500: stage-1 numbers screen (all 500)")]
    home = (f"<h1>India value research</h1><p class=\"meta\">Buffett/Munger-style checklists on Indian listed companies · prices to 18 Dec 2026</p>"
            f"<div class=\"cards\"><a class=\"card\" href=\"companies.html\"><b>{len(results)}</b>companies fully checklisted</a>"
            f"<div class=\"card\"><b>{n['PASS']}</b>✅ Pass</div><div class=\"card\"><b>{n['GREY']}</b>❓ Grey zone</div>"
            f"<div class=\"card\"><b>{n['FAIL']}</b>❌ Fail</div></div><h2 id=\"reports\">Index reports</h2><ul>"
            + "".join(f'<li><a href="{u}">{t}</a></li>' for u, t in screens) + "</ul>"
            "<h2>How it works</h2><ol><li><b>Numbers screen:</b> every Nifty 500 member against 7 quality rules plus an "
            "India cash-conversion veto (separate rules for lenders and insurers).</li><li><b>Full checklist:</b> the strongest "
            "survivors get a full report with two-source numbers, governance checks (promoter pledges, related parties, "
            "auditors) and a margin-of-safety test.</li><li><b>Audit:</b> every Pass is re-checked independently against "
            "company filings.</li></ol>")
    write(out, "index.html", page("Home", home, 0))
    about = ("<h1>About</h1><p>Research notes on Indian listed companies, produced with AI research agents following a "
             "value-investing checklist (business quality, moat, management, margin of safety) and India-specific red flags.</p>"
             "<p>The method and tools are adapted from the open-source <a href=\"https://github.com/xbtlin/ai-berkshire\">AI Berkshire</a> "
             "project (MIT licence, © 2026 xbtlin). The India data pipeline, screens and reports on this site are separate work.</p>"
             "<h2>Limits</h2><ul><li>Prices are NSE closes to 18 Dec 2026; fundamentals from company filings, Screener.in and "
             "other public sources, cross-checked where possible.</li><li>Estimates are marked (est.). Star ratings are not "
             "calibrated across companies.</li><li>Nothing here is investment advice.</li></ul>")
    write(out, "about.html", page("About", about, 0))
    write(out, "404.html", page("Not found", '<h1>Page not found</h1><p><a href="index.html">Home</a></p>', 0))
    return dict(report_pages=len(sources), results=len(results), rejects=len(rejects),
                pdfs=len(list(out.rglob("*.pdf"))))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", default=str(REPO / "local" / "site_aib"))
    a = ap.parse_args(argv)
    print(f"built {a.out}: {build(Path(a.out))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
