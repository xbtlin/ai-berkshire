"""Rebuild the full, pre-sampling US panel. Python 3.10+, local SEC ZIPs only.

Download {year}q1.zip for each year in SHA256 from
https://www.sec.gov/files/dera/data/financial-statement-data-sets/
then run python3 -S build.py /path/to/zips /tmp/panel.csv [--verify]
Schema and rounding rules: https://www.sec.gov/files/financial-statement-data-sets.pdf
"""
import argparse
import csv
import hashlib
import io
from collections import Counter, defaultdict
from datetime import datetime
from decimal import Decimal
from pathlib import Path
from zipfile import ZipFile

SHA256 = {
    2013: "329f4e3e40c0351001037ad1dea3fd28c07100f6f6d6d64d5998ea01b060a790",
    2014: "bf55481c6e0088fb45e8efeb2d8de6912a9c3533da918376a24ca5f84144680f",
    2015: "baa9e434480b8299593b781e8156f855e0c4548677329f166f495cbae287e52e",
    2023: "479638c1be4088fa2ae42d2947468913eaff5ad0f093c412ba4340af8a8f791e",
    2024: "94c7894b00903f8ff7186c4250ba1c1daa1bde8b3a0b26fae68f72608b2ffc9b",
    2025: "4386e7057cc216b6fc729d8f957998acb831d29be7b16f6d8ed0f6b1ab74eba5",
}
BASE_YEARS = (2012, 2013, 2014)
PROFIT = "NetIncomeLoss"
SALES = ("Revenues", "SalesRevenueNet")
EXTRA = ("NetCashProvidedByUsedInOperatingActivities", "PaymentsToAcquirePropertyPlantAndEquipment",
         "Assets", "Liabilities", "ResearchAndDevelopmentExpense", "OperatingIncomeLoss",
         "StockholdersEquity")
AT_END = {"Assets", "Liabilities", "StockholdersEquity"}
FIELDS = ("cik,sic,year,adsh,filed,revenue_tag,prev_revenue,prev_profit,revenue,profit,"
          "target_adsh,target_filed,target_profit,status,name").split(",") + list(EXTRA)

# attrition.md controls, in USD. Never substitute a different profit tag or zero.
ATTRITION = {
    ("96289", "2013"):   ("no_filing", "-400200000", ""),
    ("945436", "2014"):  ("no_filing", "-1180400000", ""),
    ("931336", "2014"):  ("no_filing", "-20296000", ""),
    ("1418091", "2014"): ("no_filing", "-577820000", ""),
    ("1064728", "2014"): ("missing_profit", "-787000000", ""),
    ("895126", "2014"):  ("matched", "1917000000", "-714000000"),
}


def verified_zip(folder, year):
    path = folder / f"{year}q1.zip"
    digest = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            digest.update(block)
    if digest.hexdigest() != SHA256[year]:
        raise ValueError(f"{path}: SHA-256 mismatch, check SEC archive version")
    return ZipFile(path)


def filings(archive, year):
    """Identify the eligible accession before looking at any reported amount."""
    filings_by_cik = defaultdict(list)
    with io.TextIOWrapper(archive.open("sub.txt"), encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE):
            if row["form"] == "10-K" and f"{year+1}0101" <= row["filed"] <= f"{year+1}0331":
                filings_by_cik[row["cik"]].append(row)
    eligible, excluded = {}, {}
    for cik, rows in filings_by_cik.items():
        if len(rows) != 1:
            excluded[cik] = "ambiguous_filing"
            continue
        r = rows[0]
        if (r["fye"] != "1231" or r["period"] != f"{year}1231" or r["fy"] != str(year)
                or r["fp"] != "FY" or r["countryba"] != "US" or r["nciks"] != "1"
                or (year in BASE_YEARS and len(r["sic"]) != 4)):
            excluded[cik] = "ineligible_filing"
            continue
        r["filed"] = datetime.strptime(r["filed"], "%Y%m%d").date().isoformat()
        eligible[cik] = r
    return eligible, excluded


def facts(archive, accessions, year):
    """Require face-statement tags for sales and profit only, allow other filing facts as context."""
    tags = (PROFIT, *SALES) if year in BASE_YEARS else (PROFIT,)
    keep = {tag.encode() for tag in tags}
    context = {}
    if year in BASE_YEARS:
        context = {tag.encode(): b"0" if tag in AT_END else b"4" for tag in EXTRA}
    dates = {f"{y}1231".encode(): y for y in (year, year - 1)}
    accessions = {adsh.encode() for adsh in accessions}
    face = set()
    with archive.open("pre.txt") as f:
        for line in f:
            adsh, _, _, stmt, parenthetical, _, tag, version, _ = line.split(b"\t", 8)
            if (tag in keep and adsh in accessions and stmt in (b"IS", b"CI")
                    and parenthetical == b"0" and version.startswith(b"us-gaap/")):
                face.add((adsh, tag, version))
    amounts = defaultdict(lambda: defaultdict(list))
    with archive.open("num.txt") as f:
        for line in f:
            adsh, tag, version, end, qtrs, unit, segments, coreg, value, _ = line.split(b"\t", 9)
            if unit != b"USD" or segments or coreg or not value or end not in dates:
                continue
            if tag in keep:
                if qtrs != b"4" or (adsh, tag, version) not in face:
                    continue
            elif (context.get(tag) != qtrs or dates[end] != year or adsh not in accessions
                  or not version.startswith(b"us-gaap/")):
                continue
            amounts[adsh.decode()][tag.decode(), dates[end]].append(Decimal(value.decode()))
    return amounts


def unique(values):
    """Keep a single whole-dollar USD amount, including explicit zero."""
    if len(values) == 1 and values[0].is_finite() and values[0] == int(values[0]):
        return int(values[0])
    return None


def read_year(folder, year):
    with verified_zip(folder, year + 1) as archive:
        selected, skipped = filings(archive, year)
        data = facts(archive, (r["adsh"] for r in selected.values()), year)
    valid = {}
    for cik, r in selected.items():
        amounts = data[r["adsh"]]
        profit = unique(amounts[PROFIT, year])
        if profit is None:
            skipped[cik] = "ambiguous_profit" if amounts[PROFIT, year] else "missing_profit"
            continue
        row = dict(adsh=r["adsh"], filed=r["filed"], profit=profit)
        if year in BASE_YEARS:
            prev = unique(amounts[PROFIT, year - 1])
            sales = [tag for tag in SALES if amounts[tag, year] or amounts[tag, year - 1]]
            if prev is None or len(sales) != 1:
                skipped[cik] = "incomplete_or_ambiguous_history"
                continue
            revenue = [unique(amounts[sales[0], y]) for y in (year - 1, year)]
            if any(v is None or v <= 0 for v in revenue):
                skipped[cik] = "invalid_revenue"
                continue
            row.update(cik=cik, sic=r["sic"], year=year, name=r["name"], revenue_tag=sales[0],
                       prev_revenue=revenue[0], prev_profit=prev, revenue=revenue[1])
            row.update({tag: unique(amounts[tag, year]) for tag in EXTRA})
        valid[cik] = row
    print(year, "eligible", len(valid), "exclusions", dict(sorted(Counter(skipped.values()).items())))
    return valid, skipped


def candidates(folder):
    for year in BASE_YEARS:
        inputs, _ = read_year(folder, year)
        labels, skipped = read_year(folder, year + 10)
        for cik in sorted(inputs, key=int):
            if cik in labels:
                target = {"target_" + key: value for key, value in labels[cik].items()}
                yield dict(inputs[cik], status="matched", **target)
            else:
                yield dict(inputs[cik], status=skipped.get(cik, "no_filing"))


def keyed(path, fields):
    rows = {}
    with path.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != fields:
            raise ValueError(f"{path.name}: unexpected header")
        for r in reader:
            key = (r["cik"], r["year"])
            if key in rows or None in r or None in r.values():
                raise ValueError(f"{path.name}: duplicate or malformed row {key}")
            rows[key] = r
    return rows


def verify(output, panel=Path(__file__).resolve().parent):
    """Compare the serialized reconstruction to both frozen projections and six controls."""
    full = keyed(output, FIELDS)
    with (panel / "firms.csv").open(encoding="utf-8", newline="") as f:
        firms = [r["firm"] for r in csv.DictReader(f) if r["firm"].isdecimal()]
    if not firms or len(firms) != len(set(firms)):
        raise ValueError("firms.csv: empty or duplicate SEC selection")
    expected = {(cik, str(y)) for cik in firms for y in BASE_YEARS}
    for key in sorted(expected):
        if key in ATTRITION or full.get(key, {}).get("status") != "matched":
            raise ValueError(f"missing, unmatched or reserved SEC window {key}")
    for name, target in (("sec_inputs.csv", False), ("sec_outcomes.csv", True)):
        fields = [k for k in FIELDS if k in ("cik", "year")
                  or (k != "status" and k.startswith("target_") == target)]
        saved = keyed(panel / name, fields)
        if saved.keys() != expected:
            raise ValueError(f"{name}: missing {expected - saved.keys()}, extra {saved.keys() - expected}")
        for key, row in saved.items():
            for k, value in row.items():
                if value != full[key][k]:
                    raise ValueError(f"{name} {key} {k}: saved {value!r}, rebuilt {full[key][k]!r}")
    for key, control in ATTRITION.items():
        actual = tuple(full.get(key, {}).get(k) for k in ("status", "profit", "target_profit"))
        if actual != control:
            raise ValueError(f"attrition.md {key}: expected {control}, rebuilt {actual}")
    return len(firms), len(expected), len(ATTRITION)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--verify", action="store_true", help="check both frozen SEC extracts and attrition controls")
    args = parser.parse_args()
    rows = list(candidates(args.folder))
    print("total", len(rows), "unique CIKs", len({r["cik"] for r in rows}),
          "status", dict(sorted(Counter(r["status"] for r in rows).items())))
    with args.output.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    if args.verify:
        firms, windows, controls = verify(args.output)
        print(f"verified {firms} SEC firms, {windows} windows, {controls} attrition controls")
