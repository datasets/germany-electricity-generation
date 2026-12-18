"""Download Germany's monthly electricity generation by source and total load from the SMARD chart-data API
(Bundesnetzagentur) into archive/.

For each filter id the index lists one file per year (named by the year's start timestamp in ms); each file has
monthly values in MWh. Saves archive/smard-monthly.json: {filter_id: [[timestamp_ms, mwh_or_null], ...]}, sorted.
Wholesale prices are not fetched: SMARD has them under licence review.

    python3 scripts/fetch.py
"""
import json, pathlib, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://www.smard.de/app/chart_data/{f}/DE/"
FILTERS = [1223, 1224, 1225, 1226, 1227, 1228, 4066, 4067, 4068, 4069, 4070, 4071, 410]


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "datahub.io data bot"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read())


def main():
    out = {}
    for f in FILTERS:
        stamps = get(BASE.format(f=f) + "index_month.json")["timestamps"]
        series = {}
        for t in stamps:
            for ts, v in get(BASE.format(f=f) + f"{f}_DE_month_{t}.json")["series"]:
                series[ts] = v
        if len(series) < 100:  # nuclear (1224) ends after the last plants closed in April 2023
            raise SystemExit(f"filter {f}: only {len(series)} months")
        out[str(f)] = sorted(series.items())
    (ROOT / "archive" / "smard-monthly.json").write_text(json.dumps(out, indent=0, sort_keys=True) + "\n")
    print("fetched", len(out), "series")


if __name__ == "__main__":
    main()
