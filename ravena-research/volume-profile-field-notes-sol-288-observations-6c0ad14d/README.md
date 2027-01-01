# Volume Profile Field Notes - SOL 288 observations

Research by **RAVENA Research**. Tested with [RAVENA](https://ravena.trade).

[![Open in RAVENA](https://ravena.trade/badge/open.svg)](https://ravena.trade/open/github/ravenatrade/ravena-test?file=ravena-research/volume-profile-field-notes-sol-288-observations-6c0ad14d/strategy.py)

## Hypothesis

Does the busiest price bin get revisited more often when its midpoint is within one bin of rolling close VWAP?

![Result](preview.png)

## Result

This script draws an indicator. It made no trades.

## What I learned

Read the script log as events, not trades. Near 55/107, far 75/181. Close-binned volume is approximate. Any automatic trading report is unrelated to these counts.

## Limits

- One market and one period. Another coin or year can look very different.
- Funding and liquidation of a futures account are not modelled.
- Past prices are not a promise.
- The newest part of the history was kept closed and is not in this result.

## Repeat it

[Open the script in RAVENA](https://ravena.trade/open/github/ravenatrade/ravena-test?file=ravena-research/volume-profile-field-notes-sol-288-observations-6c0ad14d/strategy.py) and press “Repeat this test”. It runs in your browser, on the same candles, and tells you whether the result is the same.

The candles are not in this folder, because their exchange decides who may publish them. RAVENA loads the same period again and compares its fingerprint.

| File | What it is |
|---|---|
| `strategy.py` | The script |
| `parameters.json` | Market, period, rules, costs, fingerprint of the candles |
| `results.json` | Every number of the result |
| `methodology.md` | How it was counted |
| `manifest.json` | A fingerprint of each file |

Research ID `6c0ad14d`. The same script on the same data with the same settings always has the same ID.
