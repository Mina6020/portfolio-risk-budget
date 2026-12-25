# Portfolio risk budget

**Investment research · Illustrative model**

## Research question
How does asset correlation change portfolio volatility?

## Visual analysis
![Scenario analysis](scenario-chart.svg)

## Method
Use a two-asset covariance model with 60/40 weights and 18% and 7% annual volatilities. Compare correlations from -0.8 to 0.8. The calculation and assumptions are in [model.py](model.py). Run `python3 model.py` to print the scenario values.

## Interpretation
Compare the scenarios to identify the sensitivity of the result to the stated assumptions. Values are illustrative and do not represent investment performance.

## Limitations
Constant covariance and two long-only assets. Volatility does not capture all downside risks. This educational example is not investment advice.

## Research interpretation

**Working view.** Correlation changes portfolio volatility even when weights and standalone volatilities stay fixed.

**Evidence and calculation.** At 60/40 weights and 18%/7% asset volatility, changing correlation from -0.8 to +0.8 moves modeled volatility from 8.72% to 13.15%.

**Counterargument.** Historical correlations can shift in stress, and volatility does not capture all tail risks.

**Decision and monitoring.** Review risk contributions under stressed correlations and check concentration alongside volatility.
