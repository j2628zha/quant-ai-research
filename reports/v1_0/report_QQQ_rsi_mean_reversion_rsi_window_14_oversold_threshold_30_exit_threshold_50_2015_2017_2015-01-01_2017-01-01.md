# Experiment Report

## Strategy Information

- Strategy Name: RSI Mean Reversion
- Strategy Version: 1.0
- Hypothesis: When RSI is deeply oversold, short-term mean reversion may occur. The strategy exits when RSI normalizes.

## Data

- Ticker: QQQ
- Date Range: 2015-01-01 to 2017-01-01
- Benchmark: Buy-and-Hold QQQ

## Parameters

- rsi_window: 14
- oversold_threshold: 30
- exit_threshold: 50
- strategy_type: rsi_mean_reversion
- period_name: 2015_2017
- data_start_date: 2014-01-01
- warmup_months: 12
- use_cache: True
- cache_dir: data/raw
- force_download: False

- Transaction Cost Included: Yes
- Transaction Cost: 0.10%

## Strategy Metrics

- Total Return: 12.09%
- Annualized Return: 5.87%
- Annualized Volatility: 10.41%
- Sharpe Ratio: 0.56
- Maximum Drawdown: -8.58%
- Calmar Ratio: 0.68
- Sortino Ratio: 0.28
- Win Rate: 7.54%
- Average Daily Return: 0.02%
- Best Day: 5.04%
- Worst Day: -4.47%
- Exposure: 12.90%
- Number of Trades: 14
- Trades Per Year: 7.00

## Benchmark Metrics

- Total Return: 17.56%
- Annualized Return: 8.42%
- Annualized Volatility: 17.03%
- Sharpe Ratio: 0.49
- Maximum Drawdown: -16.10%
- Calmar Ratio: 0.52
- Sortino Ratio: 0.66
- Win Rate: 52.38%
- Average Daily Return: 0.04%
- Best Day: 5.04%
- Worst Day: -4.37%
- Exposure: 100.00%
- Number of Trades: 0
- Trades Per Year: 0.00

## Research Critique

The strategy underperformed the buy-and-hold benchmark in total return. The strategy achieved a higher Sharpe ratio than the benchmark, suggesting better risk-adjusted performance in this period. The strategy had a smaller maximum drawdown than the benchmark, which suggests defensive behavior in this period. This result is for QQQ, strategy RSI Mean Reversion (rsi_mean_reversion), during period 2015_2017, from 2015-01-01 to 2017-01-01. Indicator warm-up data started from 2014-01-01, but performance metrics were calculated only inside the official period. This is not financial advice. The result should be treated as a research observation only. A robust strategy should not depend on one favorable market regime. Exposure, trade count, transaction costs, and drawdown behavior should be reviewed before treating the result as meaningful.

## Next Suggested Experiment

Compare this result with the same strategy across all periods and tickers. Focus on stability, exposure, trading frequency, drawdown control, and robustness rather than one best result.

## Risk Notes

- This result is based on historical data only.
- It does not guarantee future performance.
- Signals should be shifted before calculating returns.
- Transaction costs are included.
- The strategy should be compared against benchmark performance before being considered meaningful.
- Potential risks include look-ahead bias, data leakage, overfitting, survivorship bias, parameter mining, and regime dependence.
