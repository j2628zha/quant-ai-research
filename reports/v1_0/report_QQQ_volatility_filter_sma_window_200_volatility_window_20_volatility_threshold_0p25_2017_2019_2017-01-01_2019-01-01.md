# Experiment Report

## Strategy Information

- Strategy Name: Volatility Filter
- Strategy Version: 1.0
- Hypothesis: The strategy holds the asset only when price is above its long-term moving average and realized volatility is below a risk threshold.

## Data

- Ticker: QQQ
- Date Range: 2017-01-01 to 2019-01-01
- Benchmark: Buy-and-Hold QQQ

## Parameters

- sma_window: 200
- volatility_window: 20
- volatility_threshold: 0.25
- strategy_type: volatility_filter
- period_name: 2017_2019
- data_start_date: 2016-01-01
- warmup_months: 12
- use_cache: True
- cache_dir: data/raw
- force_download: False

- Transaction Cost Included: Yes
- Transaction Cost: 0.10%

## Strategy Metrics

- Total Return: 29.37%
- Annualized Return: 13.80%
- Annualized Volatility: 12.84%
- Sharpe Ratio: 1.07
- Maximum Drawdown: -15.80%
- Calmar Ratio: 0.87
- Sortino Ratio: 1.09
- Win Rate: 48.41%
- Average Daily Return: 0.06%
- Best Day: 3.72%
- Worst Day: -4.40%
- Exposure: 82.47%
- Number of Trades: 7
- Trades Per Year: 3.51

## Benchmark Metrics

- Total Return: 31.32%
- Annualized Return: 14.66%
- Annualized Volatility: 17.76%
- Sharpe Ratio: 0.83
- Maximum Drawdown: -22.80%
- Calmar Ratio: 0.64
- Sortino Ratio: 0.97
- Win Rate: 57.97%
- Average Daily Return: 0.06%
- Best Day: 6.24%
- Worst Day: -4.58%
- Exposure: 100.00%
- Number of Trades: 0
- Trades Per Year: 0.00

## Research Critique

The strategy underperformed the buy-and-hold benchmark in total return. The strategy achieved a higher Sharpe ratio than the benchmark, suggesting better risk-adjusted performance in this period. The strategy had a smaller maximum drawdown than the benchmark, which suggests defensive behavior in this period. This result is for QQQ, strategy Volatility Filter (volatility_filter), during period 2017_2019, from 2017-01-01 to 2019-01-01. Indicator warm-up data started from 2016-01-01, but performance metrics were calculated only inside the official period. This is not financial advice. The result should be treated as a research observation only. A robust strategy should not depend on one favorable market regime. Exposure, trade count, transaction costs, and drawdown behavior should be reviewed before treating the result as meaningful.

## Next Suggested Experiment

Compare this result with the same strategy across all periods and tickers. Focus on stability, exposure, trading frequency, drawdown control, and robustness rather than one best result.

## Risk Notes

- This result is based on historical data only.
- It does not guarantee future performance.
- Signals should be shifted before calculating returns.
- Transaction costs are included.
- The strategy should be compared against benchmark performance before being considered meaningful.
- Potential risks include look-ahead bias, data leakage, overfitting, survivorship bias, parameter mining, and regime dependence.
