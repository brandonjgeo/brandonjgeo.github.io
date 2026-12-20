#!/usr/bin/env python3
"""Fetch five years of S&P 500 and Nasdaq-100 daily closes for the chart post.

Source: FRED, Federal Reserve Bank of St. Louis (series SP500 and NASDAQ100).
Its CSV download needs no API key.

Writes blog/assets/data/sp500-vs-nasdaq100.json with each index rebased to 100
on the first trading day of the window, so the page never calls a third-party
API. The file is only rewritten when the data changes.

    python3 blog/_build/fetch_indexes.py           fetch and write
    python3 blog/_build/fetch_indexes.py --check   fetch and validate only

Standard library only.
"""

from __future__ import annotations

import csv
import datetime as dt
import io
import json
import sys
import time
import urllib.request
from pathlib import Path

SERIES = {
    "sp500": {"name": "S&P 500", "fred": "SP500"},
    "ndx": {"name": "Nasdaq-100", "fred": "NASDAQ100"},
}
YEARS = 5
FRED_CSV = "https://fred.stlouisfed.org/graph/fredgraph.csv?id={id}&cosd={start}"
OUT = Path(__file__).resolve().parent.parent / "assets" / "data" / "sp500-vs-nasdaq100.json"
MIN_POINTS = 1000          # about four years of trading days; fewer means a bad download
STALE_DAYS = 10            # warn when the newest close is older than this


def download(series_id: str, start: dt.date) -> dict[dt.date, float]:
    url = FRED_CSV.format(id=series_id, start=start.isoformat())
    request = urllib.request.Request(url, headers={"User-Agent": "brandonjgeo-blog-data/1.0"})
    last_error: Exception | None = None
    for attempt, wait in enumerate((0, 15, 45), start=1):
        if wait:
            time.sleep(wait)
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                text = response.read().decode("utf-8")
            return parse(text, series_id)
        except Exception as error:  # network errors and bad files alike get a retry
            last_error = error
            print(f"{series_id}: attempt {attempt} failed: {error}", file=sys.stderr)
    sys.exit(f"{series_id}: could not download from FRED ({last_error})")


def parse(text: str, series_id: str) -> dict[dt.date, float]:
    rows = list(csv.reader(io.StringIO(text)))
    if not rows or len(rows[0]) < 2 or rows[0][1].strip() != series_id:
        raise ValueError(f"unexpected header {rows[0] if rows else 'empty file'}")
    values: dict[dt.date, float] = {}
    for row in rows[1:]:
        if len(row) < 2 or row[1].strip() in {"", "."}:
            continue  # market holidays come through as blanks
        values[dt.date.fromisoformat(row[0])] = float(row[1])
    return values


def build(raw: dict[str, dict[dt.date, float]]) -> dict:
    common = sorted(set.intersection(*(set(v) for v in raw.values())))
    if not common:
        sys.exit("The two series share no dates.")
    end = common[-1]
    try:
        cutoff = end.replace(year=end.year - YEARS)
    except ValueError:  # Feb 29
        cutoff = end.replace(year=end.year - YEARS, day=28)
    dates = [d for d in common if d >= cutoff]
    if len(dates) < MIN_POINTS:
        sys.exit(f"Only {len(dates)} shared trading days since {cutoff}; expected at least {MIN_POINTS}.")
    values = {}
    for key, series in raw.items():
        base = series[dates[0]]
        values[key] = [round(series[d] / base * 100, 2) for d in dates]
    return {
        "source": "FRED, Federal Reserve Bank of St. Louis",
        "series": {key: {"name": s["name"], "fred": s["fred"]} for key, s in SERIES.items()},
        "note": "Daily closes, price only (dividends not included), rebased to 100 on the first day.",
        "start": dates[0].isoformat(),
        "end": end.isoformat(),
        "dates": [d.isoformat() for d in dates],
        "values": values,
    }


def main() -> None:
    check = "--check" in sys.argv[1:]
    today = dt.date.today()
    start = today.replace(year=today.year - YEARS) - dt.timedelta(days=21)
    raw = {key: download(s["fred"], start) for key, s in SERIES.items()}
    data = build(raw)

    end = dt.date.fromisoformat(data["end"])
    if (today - end).days > STALE_DAYS:
        print(f"Warning: the newest shared close is {end}, {(today - end).days} days ago.", file=sys.stderr)
    summary = ", ".join(f"{s['name']} {data['values'][k][-1] - 100:+.1f}%" for k, s in SERIES.items())
    print(f"{len(data['dates'])} trading days, {data['start']} to {data['end']}: {summary}")
    if check:
        return

    previous = None
    if OUT.exists():
        previous = json.loads(OUT.read_text(encoding="utf-8"))
        previous.pop("updated", None)
    if previous == data:
        print("Data unchanged.")
        return
    data["updated"] = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUT.relative_to(OUT.parents[2])}")


if __name__ == "__main__":
    main()
