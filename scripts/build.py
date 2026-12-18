"""Build US goods trade by country from the Census Bureau's country.xlsx.

Source: https://www.census.gov/foreign-trade/balance/country.xlsx
(U.S. Trade in Goods by Country, millions of US dollars, not seasonally
adjusted except the "World, Seasonally Adjusted" row).

Writes:
  data/monthly.csv          countries, one row per country and month
  data/annual.csv           countries, one row per country and year
  data/groups-monthly.csv   Census groupings (world, EU, continents, ...)

The file fills months not yet released with 0, so months after the latest
month with any world trade are dropped. In annual.csv the current year is
year to date; the `months` column says how many months it covers.
"""
import csv
import hashlib
import io
import json
import sys
import urllib.request
from pathlib import Path

import openpyxl

URL = "https://www.census.gov/foreign-trade/balance/country.xlsx"
ROOT = Path(__file__).resolve().parent.parent
MONTHS = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
WORLD_NSA = "0015"


def fetch(path=None):
    if path:
        return Path(path).read_bytes()
    req = urllib.request.Request(URL, headers={"User-Agent": "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


def num(v):
    return round(float(v or 0), 6)


def fmt(v):
    s = f"{v:.6f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def main():
    raw = fetch(sys.argv[1] if len(sys.argv) > 1 else None)
    wb = openpyxl.load_workbook(io.BytesIO(raw), read_only=True)
    ws = wb.active
    rows = ws.iter_rows(values_only=True)
    header = list(next(rows))
    col = {h: i for i, h in enumerate(header)}
    recs = []
    for r in rows:
        if not r or not r[0]:
            continue
        year, code, name = str(r[col["year"]]), str(r[col["CTY_CODE"]]).zfill(4), str(r[col["CTYNAME"]]).strip()
        imp = [num(r[col["I" + m]]) for m in MONTHS]
        exp = [num(r[col["E" + m]]) for m in MONTHS]
        recs.append((int(year), code, name, imp, exp))
    if len(recs) < 8000:
        sys.exit(f"Only {len(recs)} country-year rows; refusing to build")

    # Latest released month: last month with world (NSA) imports or exports.
    latest = None
    for year, code, _, imp, exp in recs:
        if code != WORLD_NSA:
            continue
        for m in range(12):
            if imp[m] or exp[m]:
                latest = max(latest or (0, 0), (year, m + 1))
    if not latest:
        sys.exit("No world total found")

    monthly, groups, annual = [], [], []
    for year, code, name, imp, exp in sorted(recs, key=lambda x: (x[0], x[1])):
        is_group = int(code) < 1000
        n = 12 if year < latest[0] else latest[1] if year == latest[0] else 0
        for m in range(n):
            row = [f"{year}-{m + 1:02d}", code, name, fmt(imp[m]), fmt(exp[m]), fmt(round(exp[m] - imp[m], 6))]
            (groups if is_group else monthly).append(row)
        if not is_group and n:
            ti, te = round(sum(imp[:n]), 6), round(sum(exp[:n]), 6)
            annual.append([year, n, code, name, fmt(ti), fmt(te), fmt(round(te - ti, 6))])

    head = ["date", "country_code", "country", "imports", "exports", "balance"]
    for fname, data, h in [
        ("monthly.csv", monthly, head),
        ("groups-monthly.csv", groups, ["date", "group_code", "group"] + head[3:]),
        ("annual.csv", annual, ["year", "months", "country_code", "country", "imports", "exports", "balance"]),
    ]:
        with open(ROOT / "data" / fname, "w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(h)
            w.writerows(data)

    # Record what was fetched, for upkeep.
    dp_path = ROOT / "datapackage.json"
    if dp_path.exists():
        dp = json.loads(dp_path.read_text())
        dp["sources"][0]["version"] = f"data to {latest[0]}-{latest[1]:02d}; sha256 {hashlib.sha256(raw).hexdigest()}"
        dp_path.write_text(json.dumps(dp, indent=2, ensure_ascii=False) + "\n")
    print(f"latest month {latest[0]}-{latest[1]:02d}; {len(monthly)} monthly, {len(groups)} group, {len(annual)} annual rows")


if __name__ == "__main__":
    main()
