# Experiment Report

## Strategy Information

- Strategy Name: Moving Average Crossover
- Strategy Version: 1.0
- Hypothesis: A slower moving average crossover may act as a long-term trend filter and reduce drawdowns during major market declines.

## Data

- Ticker: VFV.TO
- Date Range: 2021-01-01 to 2023-01-01
- Benchmark: Buy-and-Hold VFV.TO

## Parameters

- short_window: 50
- long_window: 200
- strategy_type: ma_crossover
- period_name: 2021_2023
- data_start_date: 2020-01-01
- warmup_months: 12
- use_cache: True
- cache_dir: data/raw
- force_download: False

- Transaction Cost Included: Yes
- Transaction Cost: 0.10%

## Strategy Metrics

- Total Return: 15.84%
- Annualized Return: 7.68%
- Annualized Volatility: 10.71%
- Sharpe Ratio: 0.72
- Maximum Drawdown: -12.61%
- Calmar Ratio: 0.61
- Sortino Ratio: 0.83
- Win Rate: 34.73%
- Average Daily Return: 0.03%
- Best Day: 2.53%
- Worst Day: -2.33%
- Exposure: 63.27%
- Number of Trades: 2
- Trades Per Year: 1.01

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

The strategy achieved a higher total return than the buy-and-hold benchmark. The strategy achieved a higher Sharpe ratio than the benchmark, suggesting better risk-adjusted performance in this period. The strategy had a smaller maximum drawdown than the benchmark, which suggests defensive behavior in this period. This result is for VFV.TO, strategy Moving Average Crossover (ma_crossover), during period 2021_2023, from 2021-01-01 to 2023-01-01. Indicator warm-up data started from 2020-01-01, but performance metrics were calculated only inside the official period. This is not financial advice. The result should be treated as a research observation only. A robust strategy should not depend on one favorable market regime. Exposure, trade count, transaction costs, and drawdown behavior should be reviewed before treating the result as meaningful.

## Next Suggested Experiment

Compare this result with the same strategy across all periods and tickers. Focus on stability, exposure, trading frequency, drawdown control, and robustness rather than one best result.

## Risk Notes

- This result is based on historical data only.
- It does not guarantee future performance.
- Signals should be shifted before calculating returns.
- Transaction costs are included.
- The strategy should be compared against benchmark performance before being considered meaningful.
- Potential risks include look-ahead bias, data leakage, overfitting, survivorship bias, parameter mining, and regime dependence.
