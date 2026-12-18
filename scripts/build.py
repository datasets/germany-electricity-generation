"""Build data/*.csv from the SMARD monthly series in archive/smard-monthly.json.

Monthly values arrive in MWh, timestamped at midnight German time on the first of the month. Outputs:
- monthly.csv: GWh per source and month, plus total generation, renewable share and total load.
- annual.csv: TWh per source for complete calendar years.
Total generation leaves out pumped storage (water pumped up with electricity counted elsewhere).

    python3 scripts/build.py
"""
import csv, datetime, json, pathlib
from zoneinfo import ZoneInfo

ROOT = pathlib.Path(__file__).resolve().parent.parent
BERLIN = ZoneInfo("Europe/Berlin")
SOURCES = {  # SMARD filter id -> column
    "1223": "lignite", "4069": "hard_coal", "4071": "natural_gas", "1224": "nuclear", "1227": "other_conventional",
    "4067": "wind_onshore", "1225": "wind_offshore", "4068": "solar", "4066": "biomass", "1226": "hydro",
    "1228": "other_renewables", "4070": "pumped_storage",
}
RENEWABLE = ["wind_onshore", "wind_offshore", "solar", "biomass", "hydro", "other_renewables"]
GENERATION = [c for c in SOURCES.values() if c != "pumped_storage"]


def main():
    raw = json.loads((ROOT / "archive" / "smard-monthly.json").read_text())
    months = {}
    for fid, series in raw.items():
        col = SOURCES.get(fid, "load")
        for ts, v in series:
            d = datetime.datetime.fromtimestamp(ts / 1000, BERLIN)
            assert d.day == 1 and d.hour == 0, d
            if v is not None:
                months.setdefault(f"{d.year}-{d.month:02d}", {})[col] = v
    last = max(m for m, v in months.items() if "lignite" in v)
    rows = []
    for m in sorted(months):
        if m > last:
            continue
        v = months[m]
        row = {"month": m}
        for c in list(SOURCES.values()) + ["load"]:
            row[c] = (round(v[c] / 1000, 3) or 0) if c in v else (0 if c == "nuclear" else "")
        gen = sum(row[c] for c in GENERATION if row[c] != "")
        row["total_generation"] = round(gen, 3)
        row["renewable_share_pct"] = round(100 * sum(row[c] for c in RENEWABLE) / gen, 1)
        rows.append(row)
    cols = ["month"] + GENERATION + ["pumped_storage", "total_generation", "renewable_share_pct", "load"]
    (ROOT / "data").mkdir(exist_ok=True)
    with open(ROOT / "data" / "monthly.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows({c: r[c] for c in cols} for r in rows)
    annual = []
    for y in sorted({r["month"][:4] for r in rows}):
        ms = [r for r in rows if r["month"][:4] == y]
        if len(ms) < 12:
            continue
        row = {"year": int(y)}
        for c in GENERATION + ["pumped_storage", "total_generation", "load"]:
            row[c] = round(sum(r[c] for r in ms) / 1000, 2)
        row["renewable_share_pct"] = round(100 * sum(row[c] for c in RENEWABLE) / row["total_generation"], 1)
        annual.append(row)
    acols = ["year"] + GENERATION + ["pumped_storage", "total_generation", "renewable_share_pct", "load"]
    with open(ROOT / "data" / "annual.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=acols, lineterminator="\n")
        w.writeheader()
        w.writerows({c: r[c] for c in acols} for r in annual)
    print(len(rows), "months to", last, ";", len(annual), "years")


if __name__ == "__main__":
    main()
