# RAVENA GitHub integration test - SOLUSDT 4h

Research by **RAVENA QA**. Tested with [RAVENA](https://ravena.trade).

[![Open in RAVENA](https://ravena.trade/badge/open.svg)](https://ravena.trade/open/github/ravenatrade/ravena-test?file=ravena-research/ravena-github-integration-test-solusdt-4h-e4318193/strategy.py)

## Hypothesis

Can Indicator Lab publish a Buy the dip test to the selected GitHub repository?

![Result](preview.png)

## Result

|  |  |
|---|---|
| Net return | -22.11% |
| Just holding | -39.44% |
| Deepest fall | -48.82% |
| Trades | 9 |
| Right | 67% |
| Profit factor | 0.59 |

## What I learned

The Lab reported 9 closed trades and a profit factor of 0.59. This is a publishing test only.

## Limits

- Only 9 trades. That is too few to trust.
- One market and one period. Another coin or year can look very different.
- Funding and liquidation of a futures account are not modelled.
- Past prices are not a promise.
- The newest part of the history was kept closed and is not in this result.

## Repeat it

[Open the script in RAVENA](https://ravena.trade/open/github/ravenatrade/ravena-test?file=ravena-research/ravena-github-integration-test-solusdt-4h-e4318193/strategy.py) and press “Repeat this test”. It runs in your browser, on the same candles, and tells you whether the result is the same.

The candles are not in this folder, because their exchange decides who may publish them. RAVENA loads the same period again and compares its fingerprint.

| File | What it is |
|---|---|
| `strategy.py` | The script |
| `parameters.json` | Market, period, rules, costs, fingerprint of the candles |
| `results.json` | Every number of the result |
| `trades.csv` | Every trade |
| `methodology.md` | How it was counted |
| `manifest.json` | A fingerprint of each file |

Research ID `e4318193`. The same script on the same data with the same settings always has the same ID.
