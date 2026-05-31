# Experiment Report

## Strategy Information

- Strategy Name: Price Above SMA
- Strategy Version: 1.0
- Hypothesis: When price is above its long-term moving average, the asset may be in a favorable trend regime.

## Data

- Ticker: VFV.TO
- Date Range: 2019-01-01 to 2021-01-01
- Benchmark: Buy-and-Hold VFV.TO

## Parameters

- window: 200
- strategy_type: price_above_sma
- period_name: 2019_2021
- data_start_date: 2018-01-01
- warmup_months: 12
- use_cache: True
- cache_dir: data/raw
- force_download: False

- Transaction Cost Included: Yes
- Transaction Cost: 0.10%

## Strategy Metrics

- Total Return: 25.02%
- Annualized Return: 11.84%
- Annualized Volatility: 13.57%
- Sharpe Ratio: 0.87
- Maximum Drawdown: -18.61%
- Calmar Ratio: 0.64
- Sortino Ratio: 1.01
- Win Rate: 50.30%
- Average Daily Return: 0.05%
- Best Day: 4.29%
- Worst Day: -4.28%
- Exposure: 88.27%
- Number of Trades: 11
- Trades Per Year: 5.51

## Benchmark Metrics

- Total Return: 44.61%
- Annualized Return: 20.30%
- Annualized Volatility: 23.83%
- Sharpe Ratio: 0.85
- Maximum Drawdown: -27.43%
- Calmar Ratio: 0.74
- Sortino Ratio: 0.98
- Win Rate: 57.26%
- Average Daily Return: 0.08%
- Best Day: 9.07%
- Worst Day: -10.69%
- Exposure: 100.00%
- Number of Trades: 0
- Trades Per Year: 0.00

## Research Critique

The strategy underperformed the buy-and-hold benchmark in total return. The strategy achieved a higher Sharpe ratio than the benchmark, suggesting better risk-adjusted performance in this period. The strategy had a smaller maximum drawdown than the benchmark, which suggests defensive behavior in this period. This result is for VFV.TO, strategy Price Above SMA (price_above_sma), during period 2019_2021, from 2019-01-01 to 2021-01-01. Indicator warm-up data started from 2018-01-01, but performance metrics were calculated only inside the official period. This is not financial advice. The result should be treated as a research observation only. A robust strategy should not depend on one favorable market regime. Exposure, trade count, transaction costs, and drawdown behavior should be reviewed before treating the result as meaningful.

## Next Suggested Experiment

Compare this result with the same strategy across all periods and tickers. Focus on stability, exposure, trading frequency, drawdown control, and robustness rather than one best result.

## Risk Notes

- This result is based on historical data only.
- It does not guarantee future performance.
- Signals should be shifted before calculating returns.
- Transaction costs are included.
- The strategy should be compared against benchmark performance before being considered meaningful.
- Potential risks include look-ahead bias, data leakage, overfitting, survivorship bias, parameter mining, and regime dependence.
