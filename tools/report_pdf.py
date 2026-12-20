#!/usr/bin/env python3
"""Markdown report -> PDF (A4 landscape, page numbers), written next to each .md file.

    python3 tools/report_pdf.py reports/India-screens/nifty500-checklists-20261220.md [more.md ...]

Links to other .md files become links to their .pdf. Needs pandoc (brew install pandoc) and Playwright Chromium
(pip install playwright && playwright install chromium).
"""
from __future__ import annotations

import asyncio
import re
import subprocess
import sys
import tempfile
from pathlib import Path

CSS = """
body { font-family: "Helvetica Neue", Helvetica, Arial, sans-serif; font-size: 11pt; line-height: 1.4; color: #111; }
h1 { font-size: 19pt; margin: 0 0 6pt; } h2 { font-size: 15pt; margin: 14pt 0 4pt; border-bottom: 1px solid #ccc; }
h3 { font-size: 12.5pt; margin: 10pt 0 3pt; }
table { border-collapse: collapse; width: 100%; margin: 4pt 0 8pt; font-size: 9.5pt; page-break-inside: auto; }
tr { page-break-inside: avoid; } th, td { border: 1px solid #bbb; padding: 3pt 4pt; vertical-align: top; text-align: left; }
th { background: #eef1f5; } tr:nth-child(even) td { background: #fafafa; }
blockquote { border-left: 3px solid #999; margin: 4pt 0; padding: 2pt 8pt; color: #444; }
code { font-family: Menlo, monospace; font-size: 9.5pt; background: #f3f3f3; padding: 0 2pt; }
pre { background: #f6f6f6; padding: 6pt; font-size: 9pt; white-space: pre-wrap; }
a { color: #1a4fa0; text-decoration: none; }
"""
FOOTER = ('<div style="font-size:7pt;color:#666;width:100%;text-align:right;padding-right:12mm">'
          '<span class="pageNumber"></span> / <span class="totalPages"></span></div>')


def to_html(md: Path, css: Path, out: Path) -> None:
    title = next((ln[2:].strip() for ln in md.read_text(encoding="utf-8").splitlines() if ln.startswith("# ")), md.stem)
    subprocess.run(["pandoc", str(md), "-f", "gfm", "-t", "html5", "-s", "--metadata", f"pagetitle={title}",
                    "-c", css.as_uri(), "-o", str(out)], check=True)
    out.write_text(re.sub(r'(href="[^"]*)\.md"', r'\1.pdf"', out.read_text(encoding="utf-8")), encoding="utf-8")


async def render(pairs: list[tuple[Path, Path]]) -> None:
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        pg = await browser.new_page()
        for html_file, pdf in pairs:
            await pg.goto(html_file.resolve().as_uri())
            await pg.pdf(path=str(pdf), format="A4", landscape=True, print_background=True,
                         margin=dict(top="12mm", bottom="14mm", left="12mm", right="12mm"),
                         display_header_footer=True, header_template="<span></span>", footer_template=FOOTER)
        await browser.close()


def build(mds: list[Path]) -> list[Path]:
    with tempfile.TemporaryDirectory() as tmp:
        css = Path(tmp) / "report.css"
        css.write_text(CSS)
        pairs = []
        for i, md in enumerate(mds):
            h = Path(tmp) / f"{i}.html"
            to_html(md, css, h)
            pairs.append((h, md.with_suffix(".pdf")))
        asyncio.run(render(pairs))
    return [pdf for _, pdf in pairs]


def main(argv=None) -> int:
    mds = [Path(a) for a in (argv if argv is not None else sys.argv[1:])]
    if not mds or any(m.suffix != ".md" or not m.is_file() for m in mds):
        print(__doc__)
        return 2
    for pdf in build(mds):
        print(f"wrote {pdf}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
