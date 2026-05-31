# Experiment Report

## Strategy Information

- Strategy Name: RSI Mean Reversion
- Strategy Version: 1.0
- Hypothesis: When RSI is deeply oversold, short-term mean reversion may occur. The strategy exits when RSI normalizes.

## Data

- Ticker: SPY
- Date Range: 2017-01-01 to 2019-01-01
- Benchmark: Buy-and-Hold SPY

## Parameters

- rsi_window: 14
- oversold_threshold: 30
- exit_threshold: 50
- strategy_type: rsi_mean_reversion
- period_name: 2017_2019
- data_start_date: 2016-01-01
- warmup_months: 12
- use_cache: True
- cache_dir: data/raw
- force_download: False

- Transaction Cost Included: Yes
- Transaction Cost: 0.10%

## Strategy Metrics

- Total Return: 16.22%
- Annualized Return: 7.84%
- Annualized Volatility: 8.10%
- Sharpe Ratio: 0.97
- Maximum Drawdown: -6.38%
- Calmar Ratio: 1.23
- Sortino Ratio: 0.57
- Win Rate: 10.36%
- Average Daily Return: 0.03%
- Best Day: 5.05%
- Worst Day: -3.03%
- Exposure: 17.13%
- Number of Trades: 13
- Trades Per Year: 6.53

## Benchmark Metrics

- Total Return: 15.26%
- Annualized Return: 7.39%
- Annualized Volatility: 12.96%
- Sharpe Ratio: 0.57
- Maximum Drawdown: -19.35%
- Calmar Ratio: 0.38
- Sortino Ratio: 0.64
- Win Rate: 54.98%
- Average Daily Return: 0.03%
- Best Day: 5.05%
- Worst Day: -4.18%
- Exposure: 100.00%
- Number of Trades: 0
- Trades Per Year: 0.00

## Research Critique

The strategy achieved a higher total return than the buy-and-hold benchmark. The strategy achieved a higher Sharpe ratio than the benchmark, suggesting better risk-adjusted performance in this period. The strategy had a smaller maximum drawdown than the benchmark, which suggests defensive behavior in this period. This result is for SPY, strategy RSI Mean Reversion (rsi_mean_reversion), during period 2017_2019, from 2017-01-01 to 2019-01-01. Indicator warm-up data started from 2016-01-01, but performance metrics were calculated only inside the official period. This is not financial advice. The result should be treated as a research observation only. A robust strategy should not depend on one favorable market regime. Exposure, trade count, transaction costs, and drawdown behavior should be reviewed before treating the result as meaningful.

## Next Suggested Experiment

Compare this result with the same strategy across all periods and tickers. Focus on stability, exposure, trading frequency, drawdown control, and robustness rather than one best result.

## Risk Notes

- This result is based on historical data only.
- It does not guarantee future performance.
- Signals should be shifted before calculating returns.
- Transaction costs are included.
- The strategy should be compared against benchmark performance before being considered meaningful.
- Potential risks include look-ahead bias, data leakage, overfitting, survivorship bias, parameter mining, and regime dependence.
