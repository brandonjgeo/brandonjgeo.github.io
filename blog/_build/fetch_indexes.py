#!/usr/bin/env python3
"""Fetch five years of S&P 500 and Nasdaq-100 daily closes for the chart post.

Source: Yahoo Finance's chart endpoint for the index symbols ^GSPC and ^NDX.
It needs no API key and answers from GitHub's runners. (FRED was the first
choice, but it refuses requests from GitHub Actions.) The endpoint is
unofficial, so if it changes the job fails loudly and the post keeps showing
the last good data.

Writes blog/assets/data/sp500-vs-nasdaq100.json with each index rebased to 100
on the first trading day of the window, so the page never calls a third-party
API. The file is only rewritten when the data changes.

    python3 blog/_build/fetch_indexes.py           fetch and write
    python3 blog/_build/fetch_indexes.py --check   fetch and validate only

Standard library only.
"""

from __future__ import annotations

import datetime as dt
import json
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path
from zoneinfo import ZoneInfo

SERIES = {
    "sp500": {"name": "S&P 500", "symbol": "^GSPC"},
    "ndx": {"name": "Nasdaq-100", "symbol": "^NDX"},
}
YEARS = 5
CHART_URL = "https://query1.finance.yahoo.com/v8/finance/chart/{symbol}?period1={start}&period2={end}&interval=1d"
MARKET = ZoneInfo("America/New_York")
OUT = Path(__file__).resolve().parent.parent / "assets" / "data" / "sp500-vs-nasdaq100.json"
MIN_POINTS = 1000          # about four years of trading days; fewer means a bad download
STALE_DAYS = 10            # warn when the newest close is older than this


def download(symbol: str, start: dt.date) -> dict[dt.date, float]:
    url = CHART_URL.format(
        symbol=urllib.parse.quote(symbol),
        start=int(dt.datetime(start.year, start.month, start.day, tzinfo=dt.timezone.utc).timestamp()),
        end=int(time.time()),
    )
    request = urllib.request.Request(url, headers={"User-Agent": "brandonjgeo-blog-data/1.0"})
    last_error: Exception | None = None
    for attempt, wait in enumerate((0, 15, 45), start=1):
        if wait:
            time.sleep(wait)
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                payload = json.load(response)
            return parse(payload, symbol)
        except Exception as error:  # network errors and bad files alike get a retry
            last_error = error
            print(f"{symbol}: attempt {attempt} failed: {error}", file=sys.stderr)
    sys.exit(f"{symbol}: could not download ({last_error})")


def parse(payload: dict, symbol: str) -> dict[dt.date, float]:
    result = payload["chart"]["result"][0]
    if result["meta"].get("symbol") != symbol:
        raise ValueError(f"asked for {symbol}, got {result['meta'].get('symbol')}")
    closes = result["indicators"]["quote"][0]["close"]
    now = dt.datetime.now(MARKET)
    session_over = now.weekday() >= 5 or (now.hour, now.minute) >= (16, 30)
    values: dict[dt.date, float] = {}
    for stamp, close in zip(result["timestamp"], closes):
        if close is None:
            continue
        day = dt.datetime.fromtimestamp(stamp, MARKET).date()
        if day >= now.date() and not session_over:
            continue  # today's bar is still moving
        values[day] = float(close)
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
        "source": "Yahoo Finance",
        "series": {key: {"name": s["name"], "symbol": s["symbol"]} for key, s in SERIES.items()},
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
    raw = {key: download(s["symbol"], start) for key, s in SERIES.items()}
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
