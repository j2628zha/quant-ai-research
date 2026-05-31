# Experiment Report

## Strategy Information

- Strategy Name: Volatility Filter
- Strategy Version: 1.0
- Hypothesis: The strategy holds the asset only when price is above its long-term moving average and realized volatility is below a risk threshold.

## Data

- Ticker: VFV.TO
- Date Range: 2019-01-01 to 2021-01-01
- Benchmark: Buy-and-Hold VFV.TO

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

- Total Return: 34.28%
- Annualized Return: 15.91%
- Annualized Volatility: 12.48%
- Sharpe Ratio: 1.27
- Maximum Drawdown: -12.59%
- Calmar Ratio: 1.26
- Sortino Ratio: 1.44
- Win Rate: 49.30%
- Average Daily Return: 0.06%
- Best Day: 2.25%
- Worst Day: -4.28%
- Exposure: 85.49%
- Number of Trades: 5
- Trades Per Year: 2.50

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

The strategy underperformed the buy-and-hold benchmark in total return. The strategy achieved a higher Sharpe ratio than the benchmark, suggesting better risk-adjusted performance in this period. The strategy had a smaller maximum drawdown than the benchmark, which suggests defensive behavior in this period. This result is for VFV.TO, strategy Volatility Filter (volatility_filter), during period 2019_2021, from 2019-01-01 to 2021-01-01. Indicator warm-up data started from 2018-01-01, but performance metrics were calculated only inside the official period. This is not financial advice. The result should be treated as a research observation only. A robust strategy should not depend on one favorable market regime. Exposure, trade count, transaction costs, and drawdown behavior should be reviewed before treating the result as meaningful.

## Next Suggested Experiment

Compare this result with the same strategy across all periods and tickers. Focus on stability, exposure, trading frequency, drawdown control, and robustness rather than one best result.

## Risk Notes

- This result is based on historical data only.
- It does not guarantee future performance.
- Signals should be shifted before calculating returns.
- Transaction costs are included.
- The strategy should be compared against benchmark performance before being considered meaningful.
- Potential risks include look-ahead bias, data leakage, overfitting, survivorship bias, parameter mining, and regime dependence.
