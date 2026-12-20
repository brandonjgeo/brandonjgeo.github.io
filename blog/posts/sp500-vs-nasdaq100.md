---
title: S&P 500 vs Nasdaq-100, five years
date: 2026-12-20
description: How the two indexes have grown over the last five years, on a chart that updates itself each weekday.
---

The S&P 500 tracks 500 large US companies. The Nasdaq-100 tracks the 100 largest non-financial companies listed on the Nasdaq, so it leans more toward technology. This chart puts both on the same starting line and shows how each has grown since.

<div id="index-compare" class="ic" data-src="../assets/data/sp500-vs-nasdaq100.json">
<figure>
<ul class="ic-legend" aria-hidden="true">
<li><span class="ic-swatch ic-sp500"></span>S&amp;P 500</li>
<li><span class="ic-swatch ic-ndx"></span>Nasdaq-100</li>
</ul>
<div class="ic-frame">
<div class="ic-plot"><noscript>This chart needs JavaScript.</noscript></div>
<div class="ic-tip" hidden></div>
</div>
<figcaption>Change since <span data-ic="start">the start date</span>, daily closes through <span data-ic="end">the latest trading day</span>.</figcaption>
</figure>
<table class="ic-table">
<caption>The same five years in numbers</caption>
<thead><tr><th scope="col">Index</th><th scope="col">Change</th><th scope="col">Highest point</th><th scope="col">Largest drop from a high</th></tr></thead>
<tbody><tr><td colspan="4">Loading…</td></tr></tbody>
</table>
</div>

<style>
.ic { --ic-sp500: #257de0; --ic-ndx: #f47230; }
:root[data-theme="dark"] .ic { --ic-sp500: #338ced; --ic-ndx: #e76624; }
.ic figure { margin: 0; }
.ic-legend { display: flex; flex-wrap: wrap; gap: 6px 20px; margin: 0 0 10px; padding: 0; list-style: none; font-family: var(--sans); font-size: 14px; color: var(--text); }
.ic-legend li { display: flex; align-items: center; gap: 8px; margin: 0; }
.ic-swatch { display: inline-block; width: 14px; height: 3px; border-radius: 2px; flex: none; }
.ic-swatch.ic-sp500 { background: var(--ic-sp500); }
.ic-swatch.ic-ndx { background: var(--ic-ndx); }
.ic-frame { position: relative; }
.prose .ic-plot { min-height: 240px; font-family: var(--sans); font-size: 15px; color: var(--muted); }
.ic-plot svg { display: block; width: 100%; height: auto; overflow: visible; touch-action: pan-y; }
.ic-plot svg:focus-visible { outline: 2px solid var(--gold); outline-offset: 4px; }
.ic-grid line { stroke: var(--line); stroke-width: 1; }
.ic-grid line.ic-zero { stroke: var(--faint); stroke-dasharray: 3 3; }
.ic-grid line.ic-tick { stroke: var(--faint); }
.ic-axis { font-family: var(--sans); font-size: 12px; fill: var(--faint); font-variant-numeric: tabular-nums; }
.ic-line { fill: none; stroke-width: 2; stroke-linejoin: round; stroke-linecap: round; }
.ic-line.ic-sp500, .ic-dot.ic-sp500, .ic-mark.ic-sp500 { stroke: var(--ic-sp500); }
.ic-line.ic-ndx, .ic-dot.ic-ndx, .ic-mark.ic-ndx { stroke: var(--ic-ndx); }
.ic-dot.ic-sp500, .ic-mark.ic-sp500 { fill: var(--ic-sp500); }
.ic-dot.ic-ndx, .ic-mark.ic-ndx { fill: var(--ic-ndx); }
.ic-dot, .ic-mark { stroke: var(--bg) !important; stroke-width: 2; }
.ic-end { font-family: var(--sans); font-size: 13px; fill: var(--text); font-variant-numeric: tabular-nums; }
.ic-end-name { fill: var(--muted); }
.ic-end-value { font-weight: 600; }
.ic-cross { stroke: var(--faint); stroke-width: 1; }
.ic-hit { fill: transparent; cursor: crosshair; }
.ic-tip { position: absolute; z-index: 2; min-width: 168px; padding: 10px 12px; border: 1px solid var(--line); border-radius: 8px; background: var(--bg); box-shadow: 0 6px 20px rgba(8, 17, 30, 0.12); font-family: var(--sans); font-size: 13px; line-height: 1.4; color: var(--text); pointer-events: none; }
.ic-tip[hidden] { display: none; }
.ic-tip-date { margin-bottom: 6px; color: var(--muted); }
.ic-tip-row { display: flex; align-items: center; gap: 8px; }
.ic-tip-row strong { margin-left: auto; padding-left: 12px; font-weight: 600; font-variant-numeric: tabular-nums; color: var(--heading); }
.prose .ic-table { margin-top: 1.6em; font-size: 14px; }
.ic-table caption { margin-bottom: 8px; text-align: left; font-weight: 600; color: var(--heading); }
.ic-table td { font-variant-numeric: tabular-nums; }
</style>

<script src="../assets/charts/index-compare.js" defer></script>

## About the data

- **Source:** daily closing levels of the S&P 500 and the Nasdaq-100 from [FRED](https://fred.stlouisfed.org/), the Federal Reserve Bank of St. Louis.
- **Method:** both indexes are set to the same start on <span data-ic="start">the first trading day</span>, so the lines show percentage change. These are price returns, so dividends aren't included.
- **Updates:** the numbers refresh each weekday morning and were last updated on <span data-ic="updated">a recent trading day</span>. The five-year window moves forward with them.

This is an example of a chart post, not investment advice.
