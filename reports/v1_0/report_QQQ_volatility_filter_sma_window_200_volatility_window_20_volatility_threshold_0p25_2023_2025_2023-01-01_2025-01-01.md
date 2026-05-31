# Experiment Report

## Strategy Information

- Strategy Name: Volatility Filter
- Strategy Version: 1.0
- Hypothesis: The strategy holds the asset only when price is above its long-term moving average and realized volatility is below a risk threshold.

## Data

- Ticker: QQQ
- Date Range: 2023-01-01 to 2025-01-01
- Benchmark: Buy-and-Hold QQQ

## Parameters

- sma_window: 200
- volatility_window: 20
- volatility_threshold: 0.25
- strategy_type: volatility_filter
- period_name: 2023_2025
- data_start_date: 2022-01-01
- warmup_months: 12
- use_cache: True
- cache_dir: data/raw
- force_download: False

- Transaction Cost Included: Yes
- Transaction Cost: 0.10%

## Strategy Metrics

- Total Return: 73.23%
- Annualized Return: 31.76%
- Annualized Volatility: 16.43%
- Sharpe Ratio: 1.93
- Maximum Drawdown: -13.05%
- Calmar Ratio: 2.43
- Sortino Ratio: 2.71
- Win Rate: 51.39%
- Average Daily Return: 0.11%
- Best Day: 3.59%
- Worst Day: -3.61%
- Exposure: 89.24%
- Number of Trades: 9
- Trades Per Year: 4.52

## Benchmark Metrics

- Total Return: 95.79%
- Annualized Return: 40.11%
- Annualized Volatility: 17.93%
- Sharpe Ratio: 2.24
- Maximum Drawdown: -13.56%
- Calmar Ratio: 2.96
- Sortino Ratio: 3.39
- Win Rate: 57.77%
- Average Daily Return: 0.14%
- Best Day: 3.59%
- Worst Day: -3.61%
- Exposure: 100.00%
- Number of Trades: 0
- Trades Per Year: 0.00

## Research Critique

The strategy underperformed the buy-and-hold benchmark in total return. The strategy did not improve Sharpe ratio compared with the benchmark. The strategy had a smaller maximum drawdown than the benchmark, which suggests defensive behavior in this period. This result is for QQQ, strategy Volatility Filter (volatility_filter), during period 2023_2025, from 2023-01-01 to 2025-01-01. Indicator warm-up data started from 2022-01-01, but performance metrics were calculated only inside the official period. This is not financial advice. The result should be treated as a research observation only. A robust strategy should not depend on one favorable market regime. Exposure, trade count, transaction costs, and drawdown behavior should be reviewed before treating the result as meaningful.

## Next Suggested Experiment

Compare this result with the same strategy across all periods and tickers. Focus on stability, exposure, trading frequency, drawdown control, and robustness rather than one best result.

## Risk Notes

- This result is based on historical data only.
- It does not guarantee future performance.
- Signals should be shifted before calculating returns.
- Transaction costs are included.
- The strategy should be compared against benchmark performance before being considered meaningful.
- Potential risks include look-ahead bias, data leakage, overfitting, survivorship bias, parameter mining, and regime dependence.
