# Experiment Report

## Strategy Information

- Strategy Name: Moving Average Crossover
- Strategy Version: 1.0
- Hypothesis: A slower moving average crossover may act as a long-term trend filter and reduce drawdowns during major market declines.

## Data

- Ticker: VFV.TO
- Date Range: 2023-01-01 to 2025-01-01
- Benchmark: Buy-and-Hold VFV.TO

## Parameters

- short_window: 50
- long_window: 200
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

- Total Return: 65.59%
- Annualized Return: 28.81%
- Annualized Volatility: 11.29%
- Sharpe Ratio: 2.55
- Maximum Drawdown: -7.62%
- Calmar Ratio: 3.78
- Sortino Ratio: 4.08
- Win Rate: 58.17%
- Average Daily Return: 0.10%
- Best Day: 3.30%
- Worst Day: -2.56%
- Exposure: 100.00%
- Number of Trades: 0
- Trades Per Year: 0.00

## Benchmark Metrics

- Total Return: 65.59%
- Annualized Return: 28.81%
- Annualized Volatility: 11.29%
- Sharpe Ratio: 2.55
- Maximum Drawdown: -7.62%
- Calmar Ratio: 3.78
- Sortino Ratio: 4.08
- Win Rate: 58.17%
- Average Daily Return: 0.10%
- Best Day: 3.30%
- Worst Day: -2.56%
- Exposure: 100.00%
- Number of Trades: 0
- Trades Per Year: 0.00

## Research Critique

The strategy achieved a higher total return than the buy-and-hold benchmark. The strategy did not improve Sharpe ratio compared with the benchmark. The strategy did not reduce maximum drawdown compared with the benchmark. This result is for VFV.TO, strategy Moving Average Crossover (ma_crossover), during period 2023_2025, from 2023-01-01 to 2025-01-01. Indicator warm-up data started from 2022-01-01, but performance metrics were calculated only inside the official period. This is not financial advice. The result should be treated as a research observation only. A robust strategy should not depend on one favorable market regime. Exposure, trade count, transaction costs, and drawdown behavior should be reviewed before treating the result as meaningful.

## Next Suggested Experiment

Compare this result with the same strategy across all periods and tickers. Focus on stability, exposure, trading frequency, drawdown control, and robustness rather than one best result.

## Risk Notes

- This result is based on historical data only.
- It does not guarantee future performance.
- Signals should be shifted before calculating returns.
- Transaction costs are included.
- The strategy should be compared against benchmark performance before being considered meaningful.
- Potential risks include look-ahead bias, data leakage, overfitting, survivorship bias, parameter mining, and regime dependence.
