# Experiment Report

## Strategy Information

- Strategy Name: Volatility Filter
- Strategy Version: 1.0
- Hypothesis: The strategy holds the asset only when price is above its long-term moving average and realized volatility is below a risk threshold.

## Data

- Ticker: SPY
- Date Range: 2021-01-01 to 2023-01-01
- Benchmark: Buy-and-Hold SPY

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

- Total Return: 12.05%
- Annualized Return: 5.86%
- Annualized Volatility: 10.70%
- Sharpe Ratio: 0.55
- Maximum Drawdown: -14.64%
- Calmar Ratio: 0.40
- Sortino Ratio: 0.58
- Win Rate: 32.60%
- Average Daily Return: 0.02%
- Best Day: 2.42%
- Worst Day: -2.44%
- Exposure: 58.45%
- Number of Trades: 13
- Trades Per Year: 6.51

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

The strategy achieved a higher total return than the buy-and-hold benchmark. The strategy achieved a higher Sharpe ratio than the benchmark, suggesting better risk-adjusted performance in this period. The strategy had a smaller maximum drawdown than the benchmark, which suggests defensive behavior in this period. This result is for SPY, strategy Volatility Filter (volatility_filter), during period 2021_2023, from 2021-01-01 to 2023-01-01. Indicator warm-up data started from 2020-01-01, but performance metrics were calculated only inside the official period. This is not financial advice. The result should be treated as a research observation only. A robust strategy should not depend on one favorable market regime. Exposure, trade count, transaction costs, and drawdown behavior should be reviewed before treating the result as meaningful.

## Next Suggested Experiment

Compare this result with the same strategy across all periods and tickers. Focus on stability, exposure, trading frequency, drawdown control, and robustness rather than one best result.

## Risk Notes

- This result is based on historical data only.
- It does not guarantee future performance.
- Signals should be shifted before calculating returns.
- Transaction costs are included.
- The strategy should be compared against benchmark performance before being considered meaningful.
- Potential risks include look-ahead bias, data leakage, overfitting, survivorship bias, parameter mining, and regime dependence.
