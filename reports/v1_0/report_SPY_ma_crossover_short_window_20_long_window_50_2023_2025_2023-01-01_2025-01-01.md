# Experiment Report

## Strategy Information

- Strategy Name: Moving Average Crossover
- Strategy Version: 1.0
- Hypothesis: When the short-term moving average is above the long-term moving average, the asset may be in an upward trend.

## Data

- Ticker: SPY
- Date Range: 2023-01-01 to 2025-01-01
- Benchmark: Buy-and-Hold SPY

## Parameters

- short_window: 20
- long_window: 50
- strategy_type: ma_crossover
- period_name: 2023_2025
- data_start_date: 2022-01-01
- warmup_months: 12
- use_cache: True
- cache_dir: data/raw
- force_download: False

- Transaction Cost Included: Yes
- Transaction Cost: 0.10%

## Strategy Metrics

- Total Return: 24.80%
- Annualized Return: 11.76%
- Annualized Volatility: 10.72%
- Sharpe Ratio: 1.10
- Maximum Drawdown: -8.41%
- Calmar Ratio: 1.40
- Sortino Ratio: 1.35
- Win Rate: 41.24%
- Average Daily Return: 0.05%
- Best Day: 2.49%
- Worst Day: -2.98%
- Exposure: 74.30%
- Number of Trades: 10
- Trades Per Year: 5.02

## Benchmark Metrics

- Total Return: 58.24%
- Annualized Return: 25.91%
- Annualized Volatility: 12.81%
- Sharpe Ratio: 2.02
- Maximum Drawdown: -9.97%
- Calmar Ratio: 2.60
- Sortino Ratio: 2.96
- Win Rate: 57.37%
- Average Daily Return: 0.09%
- Best Day: 2.49%
- Worst Day: -2.98%
- Exposure: 100.00%
- Number of Trades: 0
- Trades Per Year: 0.00

## Research Critique

The strategy underperformed the buy-and-hold benchmark in total return. The strategy did not improve Sharpe ratio compared with the benchmark. The strategy had a smaller maximum drawdown than the benchmark, which suggests defensive behavior in this period. This result is for SPY, strategy Moving Average Crossover (ma_crossover), during period 2023_2025, from 2023-01-01 to 2025-01-01. Indicator warm-up data started from 2022-01-01, but performance metrics were calculated only inside the official period. This is not financial advice. The result should be treated as a research observation only. A robust strategy should not depend on one favorable market regime. Exposure, trade count, transaction costs, and drawdown behavior should be reviewed before treating the result as meaningful.

## Next Suggested Experiment

Compare this result with the same strategy across all periods and tickers. Focus on stability, exposure, trading frequency, drawdown control, and robustness rather than one best result.

## Risk Notes

- This result is based on historical data only.
- It does not guarantee future performance.
- Signals should be shifted before calculating returns.
- Transaction costs are included.
- The strategy should be compared against benchmark performance before being considered meaningful.
- Potential risks include look-ahead bias, data leakage, overfitting, survivorship bias, parameter mining, and regime dependence.
