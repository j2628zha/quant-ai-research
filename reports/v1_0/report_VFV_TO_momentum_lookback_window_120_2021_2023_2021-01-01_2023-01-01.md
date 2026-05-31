# Experiment Report

## Strategy Information

- Strategy Name: Momentum
- Strategy Version: 1.0
- Hypothesis: Assets with positive medium-term momentum may continue to perform well over the following period.

## Data

- Ticker: VFV.TO
- Date Range: 2021-01-01 to 2023-01-01
- Benchmark: Buy-and-Hold VFV.TO

## Parameters

- lookback_window: 120
- strategy_type: momentum
- period_name: 2021_2023
- data_start_date: 2020-01-01
- warmup_months: 12
- use_cache: True
- cache_dir: data/raw
- force_download: False

- Transaction Cost Included: Yes
- Transaction Cost: 0.10%

## Strategy Metrics

- Total Return: 11.74%
- Annualized Return: 5.74%
- Annualized Volatility: 10.94%
- Sharpe Ratio: 0.53
- Maximum Drawdown: -17.02%
- Calmar Ratio: 0.34
- Sortino Ratio: 0.66
- Win Rate: 37.33%
- Average Daily Return: 0.02%
- Best Day: 3.85%
- Worst Day: -2.24%
- Exposure: 68.46%
- Number of Trades: 14
- Trades Per Year: 7.04

## Benchmark Metrics

- Total Return: 12.70%
- Annualized Return: 6.20%
- Annualized Volatility: 16.03%
- Sharpe Ratio: 0.39
- Maximum Drawdown: -22.19%
- Calmar Ratio: 0.28
- Sortino Ratio: 0.56
- Win Rate: 53.29%
- Average Daily Return: 0.03%
- Best Day: 3.95%
- Worst Day: -3.43%
- Exposure: 100.00%
- Number of Trades: 0
- Trades Per Year: 0.00

## Research Critique

The strategy underperformed the buy-and-hold benchmark in total return. The strategy achieved a higher Sharpe ratio than the benchmark, suggesting better risk-adjusted performance in this period. The strategy had a smaller maximum drawdown than the benchmark, which suggests defensive behavior in this period. This result is for VFV.TO, strategy Momentum (momentum), during period 2021_2023, from 2021-01-01 to 2023-01-01. Indicator warm-up data started from 2020-01-01, but performance metrics were calculated only inside the official period. This is not financial advice. The result should be treated as a research observation only. A robust strategy should not depend on one favorable market regime. Exposure, trade count, transaction costs, and drawdown behavior should be reviewed before treating the result as meaningful.

## Next Suggested Experiment

Compare this result with the same strategy across all periods and tickers. Focus on stability, exposure, trading frequency, drawdown control, and robustness rather than one best result.

## Risk Notes

- This result is based on historical data only.
- It does not guarantee future performance.
- Signals should be shifted before calculating returns.
- Transaction costs are included.
- The strategy should be compared against benchmark performance before being considered meaningful.
- Potential risks include look-ahead bias, data leakage, overfitting, survivorship bias, parameter mining, and regime dependence.
