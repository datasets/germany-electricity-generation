"""Write datapackage.json (metadata only; data comes from scripts/build.py)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
F = lambda name, type_, desc, **kw: {"name": name, "type": type_, "description": desc, **kw}
SRC = [("lignite", "lignite (brown coal)"), ("hard_coal", "hard coal"), ("natural_gas", "natural gas"), ("nuclear", "nuclear (0 after the last plants closed in April 2023)"),
       ("other_conventional", "other conventional sources (oil, waste and others)"), ("wind_onshore", "onshore wind"), ("wind_offshore", "offshore wind"),
       ("solar", "solar"), ("biomass", "biomass"), ("hydro", "hydropower (run-of-river and reservoirs)"), ("other_renewables", "other renewables (geothermal, landfill gas and others)"),
       ("pumped_storage", "pumped storage (output; not counted in total generation)")]
def fields(unit):
    return [F(c, "number", f"Net generation from {d}, {unit}.") for c, d in SRC] + [
        F("total_generation", "number", f"Net generation from all sources except pumped storage, {unit}."),
        F("renewable_share_pct", "number", "Renewables (wind, solar, biomass, hydro, other renewables) as a percent of total generation, 1 decimal."),
        F("load", "number", f"Grid load: electricity drawn from the public grid in Germany, {unit} (excludes on-site use)."),
    ]
pkg = {
    "name": "germany-electricity-generation",
    "title": "Germany Electricity Generation by Source since 2015",
    "description": "Germany's lignite power halved in a decade, from 134 TWh in 2015 to 67 TWh in 2025, while solar doubled to 74 TWh and nuclear went from 84 TWh to zero. Monthly and annual net electricity generation by source and grid load in Germany since January 2015, from the Bundesnetzagentur's SMARD platform. Updated monthly.",
    "status": "monitored",
    "version": "2026.12.0",
    "keywords": [
        "Germany electricity generation by source", "German power mix", "Energiewende data", "Germany lignite power",
        "Germany solar power TWh", "Germany wind power", "Germany nuclear phase-out", "SMARD data", "Bundesnetzagentur electricity",
        "Germany renewable share electricity", "German coal power decline", "monthly electricity generation Germany",
    ],
    "licenses": [{"name": "CC-BY-4.0", "title": "Creative Commons Attribution 4.0 (SMARD market data; wholesale prices, under licence review, are not included); attribute \"Bundesnetzagentur | SMARD.de\"",
                  "path": "https://www.smard.de/en/datennutzung"}],
    "sources": [
        {"title": "Bundesnetzagentur, SMARD.de: realised electricity generation and grid load, Germany, monthly (chart-data API)",
         "path": "https://www.smard.de/en/downloadcenter/download-market-data"},
        {"title": "SMARD data use and licence", "path": "https://www.smard.de/en/datennutzung"},
    ],
    "upkeep": {"mode": "living", "refresh": "monthly", "workflow": ".github/workflows/update.yml", "maxLagDays": 45,
               "gate": {"resources": {"monthly": {"key": "month", "dateField": "month", "maxKeyLoss": 0, "minRows": 140},
                                      "annual": {"key": "year", "dateField": "year", "maxKeyLoss": 0, "minRows": 11}}}},
    "resources": [
        {"path": "data/annual.csv", "name": "annual", "title": "Net electricity generation by source and grid load in Germany, TWh per year",
         "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [F("year", "integer", "Calendar year (complete years only).")] + fields("TWh"), "primaryKey": ["year"]}},
        {"path": "data/monthly.csv", "name": "monthly", "title": "Net electricity generation by source and grid load in Germany, GWh per month",
         "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [F("month", "yearmonth", "Month (YYYY-MM).")] + fields("GWh"), "primaryKey": ["month"]}},
    ],
    "views": [{
        "name": "lignite-nuclear-solar",
        "title": "Germany's lignite power halved in a decade, while solar doubled and nuclear went to zero",
        "description": "Net electricity generation in Germany from lignite, solar, onshore wind and nuclear, TWh per year, 2015 to 2025. Lignite fell from 134 to 67 TWh; solar rose from 35 to 74; nuclear fell from 84 to zero after the last plants closed in April 2023.",
        "resourceName": "annual",
        "specType": "plot",
        "spec": {
            "height": 360, "marginLeft": 50,
            "x": {"tickFormat": "d", "label": None},
            "y": {"grid": True, "label": "TWh per year", "domain": [0, 145]},
            "marks": [
                {"type": "line", "x": "year", "y": "lignite", "stroke": "#7c2d12"},
                {"type": "line", "x": "year", "y": "nuclear", "stroke": "#6b7280"},
                {"type": "line", "x": "year", "y": "solar", "stroke": "#ca8a04"},
                {"type": "line", "x": "year", "y": "wind_onshore", "stroke": "#111827"},
                {"type": "text", "staticData": [{"x": 2015, "y": 133.8, "label": "Lignite"}], "x": "x", "y": "y", "text": "label", "dy": -10, "textAnchor": "start"},
                {"type": "text", "staticData": [{"x": 2016, "y": 80.2, "label": "Nuclear"}], "x": "x", "y": "y", "text": "label", "dy": -10, "textAnchor": "start"},
                {"type": "text", "staticData": [{"x": 2025, "y": 73.8, "label": "Solar"}], "x": "x", "y": "y", "text": "label", "dy": 14, "textAnchor": "end"},
                {"type": "text", "staticData": [{"x": 2023, "y": 119.0, "label": "Onshore wind"}], "x": "x", "y": "y", "text": "label", "dy": -10, "textAnchor": "middle"},
            ],
        },
    }],
}
(ROOT / "datapackage.json").write_text(json.dumps(pkg, indent=2, ensure_ascii=False) + "\n")
