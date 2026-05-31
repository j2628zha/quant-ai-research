# Experiment Report

## Strategy Information

- Strategy Name: Momentum
- Strategy Version: 1.0
- Hypothesis: Assets with positive medium-term momentum may continue to perform well over the following period.

## Data

- Ticker: SPY
- Date Range: 2021-01-01 to 2023-01-01
- Benchmark: Buy-and-Hold SPY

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

- Total Return: 6.60%
- Annualized Return: 3.25%
- Annualized Volatility: 11.34%
- Sharpe Ratio: 0.29
- Maximum Drawdown: -18.79%
- Calmar Ratio: 0.17
- Sortino Ratio: 0.32
- Win Rate: 34.99%
- Average Daily Return: 0.01%
- Best Day: 2.42%
- Worst Day: -2.45%
- Exposure: 64.02%
- Number of Trades: 14
- Trades Per Year: 7.01

## Benchmark Metrics

- Total Return: 6.79%
- Annualized Return: 3.34%
- Annualized Volatility: 19.47%
- Sharpe Ratio: 0.17
- Maximum Drawdown: -24.50%
- Calmar Ratio: 0.14
- Sortino Ratio: 0.25
- Win Rate: 50.70%
- Average Daily Return: 0.02%
- Best Day: 5.50%
- Worst Day: -4.35%
- Exposure: 100.00%
- Number of Trades: 0
- Trades Per Year: 0.00

## Research Critique

The strategy underperformed the buy-and-hold benchmark in total return. The strategy achieved a higher Sharpe ratio than the benchmark, suggesting better risk-adjusted performance in this period. The strategy had a smaller maximum drawdown than the benchmark, which suggests defensive behavior in this period. This result is for SPY, strategy Momentum (momentum), during period 2021_2023, from 2021-01-01 to 2023-01-01. Indicator warm-up data started from 2020-01-01, but performance metrics were calculated only inside the official period. This is not financial advice. The result should be treated as a research observation only. A robust strategy should not depend on one favorable market regime. Exposure, trade count, transaction costs, and drawdown behavior should be reviewed before treating the result as meaningful.

## Next Suggested Experiment

Compare this result with the same strategy across all periods and tickers. Focus on stability, exposure, trading frequency, drawdown control, and robustness rather than one best result.

## Risk Notes

- This result is based on historical data only.
- It does not guarantee future performance.
- Signals should be shifted before calculating returns.
- Transaction costs are included.
- The strategy should be compared against benchmark performance before being considered meaningful.
- Potential risks include look-ahead bias, data leakage, overfitting, survivorship bias, parameter mining, and regime dependence.
