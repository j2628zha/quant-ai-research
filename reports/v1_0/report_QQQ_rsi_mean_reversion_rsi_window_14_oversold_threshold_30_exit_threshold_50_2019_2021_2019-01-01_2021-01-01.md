# Experiment Report

## Strategy Information

- Strategy Name: RSI Mean Reversion
- Strategy Version: 1.0
- Hypothesis: When RSI is deeply oversold, short-term mean reversion may occur. The strategy exits when RSI normalizes.

## Data

- Ticker: QQQ
- Date Range: 2019-01-01 to 2021-01-01
- Benchmark: Buy-and-Hold QQQ

## Parameters

- rsi_window: 14
- oversold_threshold: 30
- exit_threshold: 50
- strategy_type: rsi_mean_reversion
- period_name: 2019_2021
- data_start_date: 2018-01-01
- warmup_months: 12
- use_cache: True
- cache_dir: data/raw
- force_download: False

- Transaction Cost Included: Yes
- Transaction Cost: 0.10%

## Strategy Metrics

- Total Return: 14.76%
- Annualized Return: 7.11%
- Annualized Volatility: 20.24%
- Sharpe Ratio: 0.35
- Maximum Drawdown: -22.42%
- Calmar Ratio: 0.32
- Sortino Ratio: 0.17
- Win Rate: 8.51%
- Average Daily Return: 0.04%
- Best Day: 8.47%
- Worst Day: -11.98%
- Exposure: 14.85%
- Number of Trades: 13
- Trades Per Year: 6.49

## Benchmark Metrics

- Total Return: 105.40%
- Annualized Return: 43.22%
- Annualized Volatility: 27.67%
- Sharpe Ratio: 1.56
- Maximum Drawdown: -28.56%
- Calmar Ratio: 1.51
- Sortino Ratio: 1.76
- Win Rate: 61.39%
- Average Daily Return: 0.16%
- Best Day: 8.47%
- Worst Day: -11.98%
- Exposure: 100.00%
- Number of Trades: 0
- Trades Per Year: 0.00

## Research Critique

The strategy underperformed the buy-and-hold benchmark in total return. The strategy did not improve Sharpe ratio compared with the benchmark. The strategy had a smaller maximum drawdown than the benchmark, which suggests defensive behavior in this period. This result is for QQQ, strategy RSI Mean Reversion (rsi_mean_reversion), during period 2019_2021, from 2019-01-01 to 2021-01-01. Indicator warm-up data started from 2018-01-01, but performance metrics were calculated only inside the official period. This is not financial advice. The result should be treated as a research observation only. A robust strategy should not depend on one favorable market regime. Exposure, trade count, transaction costs, and drawdown behavior should be reviewed before treating the result as meaningful.

## Next Suggested Experiment

Compare this result with the same strategy across all periods and tickers. Focus on stability, exposure, trading frequency, drawdown control, and robustness rather than one best result.

## Risk Notes

- This result is based on historical data only.
- It does not guarantee future performance.
- Signals should be shifted before calculating returns.
- Transaction costs are included.
- The strategy should be compared against benchmark performance before being considered meaningful.
- Potential risks include look-ahead bias, data leakage, overfitting, survivorship bias, parameter mining, and regime dependence.
