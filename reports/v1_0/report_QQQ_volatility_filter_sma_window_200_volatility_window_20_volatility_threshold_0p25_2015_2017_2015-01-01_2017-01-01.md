# Experiment Report

## Strategy Information

- Strategy Name: Volatility Filter
- Strategy Version: 1.0
- Hypothesis: The strategy holds the asset only when price is above its long-term moving average and realized volatility is below a risk threshold.

## Data

- Ticker: QQQ
- Date Range: 2015-01-01 to 2017-01-01
- Benchmark: Buy-and-Hold QQQ

## Parameters

- sma_window: 200
- volatility_window: 20
- volatility_threshold: 0.25
- strategy_type: volatility_filter
- period_name: 2015_2017
- data_start_date: 2014-01-01
- warmup_months: 12
- use_cache: True
- cache_dir: data/raw
- force_download: False

- Transaction Cost Included: Yes
- Transaction Cost: 0.10%

## Strategy Metrics

- Total Return: 1.32%
- Annualized Return: 0.66%
- Annualized Volatility: 12.70%
- Sharpe Ratio: 0.05
- Maximum Drawdown: -17.86%
- Calmar Ratio: 0.04
- Sortino Ratio: 0.06
- Win Rate: 41.07%
- Average Daily Return: 0.01%
- Best Day: 2.80%
- Worst Day: -4.37%
- Exposure: 78.77%
- Number of Trades: 16
- Trades Per Year: 8.00

## Benchmark Metrics

- Total Return: 17.56%
- Annualized Return: 8.42%
- Annualized Volatility: 17.03%
- Sharpe Ratio: 0.49
- Maximum Drawdown: -16.10%
- Calmar Ratio: 0.52
- Sortino Ratio: 0.66
- Win Rate: 52.38%
- Average Daily Return: 0.04%
- Best Day: 5.04%
- Worst Day: -4.37%
- Exposure: 100.00%
- Number of Trades: 0
- Trades Per Year: 0.00

## Research Critique

The strategy underperformed the buy-and-hold benchmark in total return. The strategy did not improve Sharpe ratio compared with the benchmark. The strategy did not reduce maximum drawdown compared with the benchmark. This result is for QQQ, strategy Volatility Filter (volatility_filter), during period 2015_2017, from 2015-01-01 to 2017-01-01. Indicator warm-up data started from 2014-01-01, but performance metrics were calculated only inside the official period. This is not financial advice. The result should be treated as a research observation only. A robust strategy should not depend on one favorable market regime. Exposure, trade count, transaction costs, and drawdown behavior should be reviewed before treating the result as meaningful.

## Next Suggested Experiment

Compare this result with the same strategy across all periods and tickers. Focus on stability, exposure, trading frequency, drawdown control, and robustness rather than one best result.

## Risk Notes

- This result is based on historical data only.
- It does not guarantee future performance.
- Signals should be shifted before calculating returns.
- Transaction costs are included.
- The strategy should be compared against benchmark performance before being considered meaningful.
- Potential risks include look-ahead bias, data leakage, overfitting, survivorship bias, parameter mining, and regime dependence.
