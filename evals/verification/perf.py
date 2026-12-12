"""Optional local timings. Run from the project root with the same reports on both versions."""
from pathlib import Path
from statistics import median
import subprocess
import sys
from time import perf_counter

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from checks_l1 import check_r_d01_explicit_math
from judge_l2 import _validate_group


def main():
    files = subprocess.check_output(["git", "ls-files", "-z", "--", "reports"]).decode().split("\0")
    docs = [Path(p) for p in files if p.endswith(".md")]
    elapsed = [0.0] * 3
    alerts = set()
    flagged = hits = 0
    for path in docs:
        text = path.read_text(encoding="utf-8")
        for i in range(3):
            start = perf_counter()
            findings = check_r_d01_explicit_math(text)["findings"]
            elapsed[i] += perf_counter() - start
        flagged += bool(findings)
        hits += len(findings)
        alerts.update(f["quote"] for f in findings)
    print(f"{len(docs)} reports, {flagged} flagged, {hits} alerts, {len(alerts)} distinct, "
          f"median scan {median(elapsed):.3f} s (excluding I/O)")

    text = Path("reports/英伟达/巴菲特Checklist-英伟达-20261121.md").read_text(encoding="utf-8")
    quotes = [s.strip() for s in text.split("。") if 12 < len(s.strip()) < 86][:20]
    if len(quotes) != 20:
        raise ValueError("Missing reference excerpts")
    rules = [{"id": str(i), "tier": "S"} for i in range(len(quotes))]
    items = {str(i): {"score": 4, "reason": "timing", "quote": q} for i, q in enumerate(quotes)}
    times = []
    for _ in range(7):
        start = perf_counter()
        _validate_group(items, rules, text, 5, 4)
        times.append(perf_counter() - start)
    print(f"{len(text)} characters, {len(quotes)} quotes, median {median(times) * 1000:.2f} ms")


if __name__ == "__main__":
    main()
