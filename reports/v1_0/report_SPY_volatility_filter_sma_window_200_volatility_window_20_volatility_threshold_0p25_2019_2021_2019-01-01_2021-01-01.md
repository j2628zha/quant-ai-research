# Experiment Report

## Strategy Information

- Strategy Name: Volatility Filter
- Strategy Version: 1.0
- Hypothesis: The strategy holds the asset only when price is above its long-term moving average and realized volatility is below a risk threshold.

## Data

- Ticker: SPY
- Date Range: 2019-01-01 to 2021-01-01
- Benchmark: Buy-and-Hold SPY

## Parameters

- sma_window: 200
- volatility_window: 20
- volatility_threshold: 0.25
- strategy_type: volatility_filter
- period_name: 2019_2021
- data_start_date: 2018-01-01
- warmup_months: 12
- use_cache: True
- cache_dir: data/raw
- force_download: False

- Transaction Cost Included: Yes
- Transaction Cost: 0.10%

## Strategy Metrics

- Total Return: 27.46%
- Annualized Return: 12.87%
- Annualized Volatility: 13.41%
- Sharpe Ratio: 0.96
- Maximum Drawdown: -12.73%
- Calmar Ratio: 1.01
- Sortino Ratio: 0.93
- Win Rate: 44.95%
- Average Daily Return: 0.05%
- Best Day: 2.56%
- Worst Day: -5.76%
- Exposure: 78.42%
- Number of Trades: 9
- Trades Per Year: 4.49

## Benchmark Metrics

- Total Return: 55.12%
- Annualized Return: 24.49%
- Annualized Volatility: 25.21%
- Sharpe Ratio: 0.97
- Maximum Drawdown: -33.72%
- Calmar Ratio: 0.73
- Sortino Ratio: 1.05
- Win Rate: 58.61%
- Average Daily Return: 0.10%
- Best Day: 9.06%
- Worst Day: -10.94%
- Exposure: 100.00%
- Number of Trades: 0
- Trades Per Year: 0.00

## Research Critique

The strategy underperformed the buy-and-hold benchmark in total return. The strategy did not improve Sharpe ratio compared with the benchmark. The strategy had a smaller maximum drawdown than the benchmark, which suggests defensive behavior in this period. This result is for SPY, strategy Volatility Filter (volatility_filter), during period 2019_2021, from 2019-01-01 to 2021-01-01. Indicator warm-up data started from 2018-01-01, but performance metrics were calculated only inside the official period. This is not financial advice. The result should be treated as a research observation only. A robust strategy should not depend on one favorable market regime. Exposure, trade count, transaction costs, and drawdown behavior should be reviewed before treating the result as meaningful.

## Next Suggested Experiment

Compare this result with the same strategy across all periods and tickers. Focus on stability, exposure, trading frequency, drawdown control, and robustness rather than one best result.

## Risk Notes

- This result is based on historical data only.
- It does not guarantee future performance.
- Signals should be shifted before calculating returns.
- Transaction costs are included.
- The strategy should be compared against benchmark performance before being considered meaningful.
- Potential risks include look-ahead bias, data leakage, overfitting, survivorship bias, parameter mining, and regime dependence.
