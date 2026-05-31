# Experiment Report

## Strategy Information

- Strategy Name: Moving Average Crossover
- Strategy Version: 1.0
- Hypothesis: When the short-term moving average is above the long-term moving average, the asset may be in an upward trend.

## Data

- Ticker: VFV.TO
- Date Range: 2017-01-01 to 2019-01-01
- Benchmark: Buy-and-Hold VFV.TO

## Parameters

- short_window: 20
- long_window: 50
- strategy_type: ma_crossover
- period_name: 2017_2019
- data_start_date: 2016-01-01
- warmup_months: 12
- use_cache: True
- cache_dir: data/raw
- force_download: False

- Transaction Cost Included: Yes
- Transaction Cost: 0.10%

## Strategy Metrics

- Total Return: 8.53%
- Annualized Return: 4.20%
- Annualized Volatility: 9.63%
- Sharpe Ratio: 0.44
- Maximum Drawdown: -9.55%
- Calmar Ratio: 0.44
- Sortino Ratio: 0.42
- Win Rate: 36.93%
- Average Daily Return: 0.02%
- Best Day: 2.44%
- Worst Day: -3.41%
- Exposure: 68.26%
- Number of Trades: 7
- Trades Per Year: 3.52

## Benchmark Metrics

- Total Return: 16.04%
- Annualized Return: 7.77%
- Annualized Volatility: 13.52%
- Sharpe Ratio: 0.57
- Maximum Drawdown: -15.80%
- Calmar Ratio: 0.49
- Sortino Ratio: 0.73
- Win Rate: 53.69%
- Average Daily Return: 0.03%
- Best Day: 5.81%
- Worst Day: -3.45%
- Exposure: 100.00%
- Number of Trades: 0
- Trades Per Year: 0.00

## Research Critique

The strategy underperformed the buy-and-hold benchmark in total return. The strategy did not improve Sharpe ratio compared with the benchmark. The strategy had a smaller maximum drawdown than the benchmark, which suggests defensive behavior in this period. This result is for VFV.TO, strategy Moving Average Crossover (ma_crossover), during period 2017_2019, from 2017-01-01 to 2019-01-01. Indicator warm-up data started from 2016-01-01, but performance metrics were calculated only inside the official period. This is not financial advice. The result should be treated as a research observation only. A robust strategy should not depend on one favorable market regime. Exposure, trade count, transaction costs, and drawdown behavior should be reviewed before treating the result as meaningful.

## Next Suggested Experiment

Compare this result with the same strategy across all periods and tickers. Focus on stability, exposure, trading frequency, drawdown control, and robustness rather than one best result.

## Risk Notes

- This result is based on historical data only.
- It does not guarantee future performance.
- Signals should be shifted before calculating returns.
- Transaction costs are included.
- The strategy should be compared against benchmark performance before being considered meaningful.
- Potential risks include look-ahead bias, data leakage, overfitting, survivorship bias, parameter mining, and regime dependence.
