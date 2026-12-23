"""Build average import tariffs by country and year from the World Bank's World Development Indicators API.

Six series: trade-weighted and simple average applied tariff, for all goods, manufactured goods and primary goods.
Writes data/tariff-rates.csv, one row per country and year. World Bank figures are kept as published; two columns are
added: eu_rate (the row repeats the European Union's figures) and outlier (one year far out of line with its neighbours).
Standard library only. Run: python3 scripts/build.py
"""
import csv
import json
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://api.worldbank.org/v2"
SERIES = {  # column: (WDI code, end of its official name)
    "weighted_all": ("TM.TAX.MRCH.WM.AR.ZS", "weighted mean, all products (%)"),
    "simple_all": ("TM.TAX.MRCH.SM.AR.ZS", "simple mean, all products (%)"),
    "weighted_manufactured": ("TM.TAX.MANF.WM.AR.ZS", "weighted mean, manufactured products (%)"),
    "simple_manufactured": ("TM.TAX.MANF.SM.AR.ZS", "simple mean, manufactured products (%)"),
    "weighted_primary": ("TM.TAX.TCOM.WM.AR.ZS", "weighted mean, primary products (%)"),
    "simple_primary": ("TM.TAX.TCOM.SM.AR.ZS", "simple mean, primary products (%)"),
}
EU = "EUU"


def get(path):
    """Fetch JSON. Retries dropped connections and server errors, never a refusal (4xx)."""
    req = urllib.request.Request(f"{API}/{path}", headers={"User-Agent": "DataHub (+https://datahub.io)"})
    for attempt in range(5):
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                head, rows = json.load(r)
            assert head["pages"] == 1, f"{path}: more than one page"
            return rows
        except urllib.error.HTTPError as e:
            if e.code < 500 or attempt == 4:
                raise
        except (OSError, ValueError):
            if attempt == 4:
                raise
        time.sleep(10 * (attempt + 1))


def neighbours(series, year):
    """Nearest published values within three years before and after, or None."""
    before = next((series[y] for y in range(year - 1, year - 4, -1) if y in series), None)
    after = next((series[y] for y in range(year + 1, year + 4) if y in series), None)
    return None if before is None or after is None else (before, after)


def outlier(series, year):
    """'high' if at least double both neighbours and 3+ points above them; 'low' if at most half and 3+ points below."""
    pair = neighbours(series, year)
    if pair is None:
        return ""
    v, lo, hi = series[year], min(pair), max(pair)
    if v >= 2 * hi and v - hi >= 3:
        return "high"
    if v <= lo / 2 and lo - v >= 3:
        return "low"
    return ""


def main():
    places = {c["id"]: c for c in get("country?format=json&per_page=400")}
    values = {}
    for col, (code, name) in SERIES.items():
        rows = get(f"country/all/indicator/{code}?format=json&per_page=20000")
        assert rows[0]["indicator"]["id"] == code and rows[0]["indicator"]["value"].endswith(name), rows[0]["indicator"]
        values[col] = {(r["countryiso3code"], int(r["date"])): r["value"] for r in rows if r["value"] is not None}
        assert len(values[col]) >= 3500, (col, len(values[col]))
        assert min(y for _, y in values[col]) == 1988, col
        assert all(v >= 0 for v in values[col].values()), col

    keys = sorted(set().union(*values.values()))
    unknown = {c for c, _ in keys} - set(places)
    assert not unknown, f"codes not in the country list: {unknown}"
    # The only group of countries with figures is the EU, which charges one shared tariff. Fail if another appears.
    groups = {c for c, _ in keys if places[c]["region"]["id"] == "NA"}
    assert groups == {EU}, groups

    by_country = {col: {} for col in ("weighted_all", "simple_all")}
    for col, d in by_country.items():
        for (c, y), v in values[col].items():
            d.setdefault(c, {})[y] = v

    out = []
    for c, y in keys:
        row = {col: values[col].get((c, y)) for col in SERIES}
        eu = {col: values[col].get((EU, y)) for col in SERIES}
        flags = [f for d in by_country.values() if y in d.get(c, {}) and (f := outlier(d[c], y))]
        assert len(set(flags)) < 2, (c, y, flags)
        out.append({
            "country_code": c, "country": places[c]["name"].strip(),
            "area_type": "union" if c == EU else "country",
            "region": "" if c == EU else places[c]["region"]["value"].strip(),
            "year": y, **{k: "" if v is None else v for k, v in row.items()},
            "eu_rate": "yes" if c == EU or row == eu else "no",
            "outlier": flags[0] if flags else "",
        })
    assert len({r["country_code"] for r in out}) >= 180 and len(out) >= 3500
    assert len({(r["country_code"], r["year"]) for r in out}) == len(out)

    with open(ROOT / "data" / "tariff-rates.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(out)
    print(f"{len(out)} rows, {len({r['country_code'] for r in out}) - 1} countries and territories plus the EU, "
          f"{min(y for _, y in keys)}-{max(y for _, y in keys)}, {sum(r['outlier'] != '' for r in out)} outliers")


if __name__ == "__main__":
    main()
