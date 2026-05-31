# Experiment Report

## Strategy Information

- Strategy Name: Volatility Filter
- Strategy Version: 1.0
- Hypothesis: The strategy holds the asset only when price is above its long-term moving average and realized volatility is below a risk threshold.

## Data

- Ticker: QQQ
- Date Range: 2021-01-01 to 2023-01-01
- Benchmark: Buy-and-Hold QQQ

## Parameters

- sma_window: 200
- volatility_window: 20
- volatility_threshold: 0.25
- strategy_type: volatility_filter
- period_name: 2021_2023
- data_start_date: 2020-01-01
- warmup_months: 12
- use_cache: True
- cache_dir: data/raw
- force_download: False

- Transaction Cost Included: Yes
- Transaction Cost: 0.10%

## Strategy Metrics

- Total Return: 2.93%
- Annualized Return: 1.46%
- Annualized Volatility: 12.45%
- Sharpe Ratio: 0.12
- Maximum Drawdown: -14.78%
- Calmar Ratio: 0.10
- Sortino Ratio: 0.11
- Win Rate: 26.64%
- Average Daily Return: 0.01%
- Best Day: 3.01%
- Worst Day: -3.49%
- Exposure: 47.51%
- Number of Trades: 7
- Trades Per Year: 3.51

## Benchmark Metrics

- Total Return: -12.86%
- Annualized Return: -6.66%
- Annualized Volatility: 26.16%
- Sharpe Ratio: -0.25
- Maximum Drawdown: -35.12%
- Calmar Ratio: -0.19
- Sortino Ratio: -0.38
- Win Rate: 50.50%
- Average Daily Return: -0.02%
- Best Day: 7.38%
- Worst Day: -5.48%
- Exposure: 100.00%
- Number of Trades: 0
- Trades Per Year: 0.00

## Research Critique

The strategy achieved a higher total return than the buy-and-hold benchmark. The strategy achieved a higher Sharpe ratio than the benchmark, suggesting better risk-adjusted performance in this period. The strategy had a smaller maximum drawdown than the benchmark, which suggests defensive behavior in this period. This result is for QQQ, strategy Volatility Filter (volatility_filter), during period 2021_2023, from 2021-01-01 to 2023-01-01. Indicator warm-up data started from 2020-01-01, but performance metrics were calculated only inside the official period. This is not financial advice. The result should be treated as a research observation only. A robust strategy should not depend on one favorable market regime. Exposure, trade count, transaction costs, and drawdown behavior should be reviewed before treating the result as meaningful.

## Next Suggested Experiment

Compare this result with the same strategy across all periods and tickers. Focus on stability, exposure, trading frequency, drawdown control, and robustness rather than one best result.

## Risk Notes

- This result is based on historical data only.
- It does not guarantee future performance.
- Signals should be shifted before calculating returns.
- Transaction costs are included.
- The strategy should be compared against benchmark performance before being considered meaningful.
- Potential risks include look-ahead bias, data leakage, overfitting, survivorship bias, parameter mining, and regime dependence.
