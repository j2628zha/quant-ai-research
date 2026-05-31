# Experiment Report

## Strategy Information

- Strategy Name: Momentum
- Strategy Version: 1.0
- Hypothesis: Assets with positive medium-term momentum may continue to perform well over the following period.

## Data

- Ticker: SPY
- Date Range: 2015-01-01 to 2017-01-01
- Benchmark: Buy-and-Hold SPY

## Parameters

- lookback_window: 120
- strategy_type: momentum
- period_name: 2015_2017
- data_start_date: 2014-01-01
- warmup_months: 12
- use_cache: True
- cache_dir: data/raw
- force_download: False

- Transaction Cost Included: Yes
- Transaction Cost: 0.10%

## Strategy Metrics

- Total Return: 6.99%
- Annualized Return: 3.44%
- Annualized Volatility: 9.96%
- Sharpe Ratio: 0.35
- Maximum Drawdown: -11.16%
- Calmar Ratio: 0.31
- Sortino Ratio: 0.44
- Win Rate: 37.70%
- Average Daily Return: 0.02%
- Best Day: 2.35%
- Worst Day: -3.59%
- Exposure: 75.40%
- Number of Trades: 30
- Trades Per Year: 15.00

## Benchmark Metrics

- Total Return: 13.44%
- Annualized Return: 6.51%
- Annualized Volatility: 14.28%
- Sharpe Ratio: 0.46
- Maximum Drawdown: -13.02%
- Calmar Ratio: 0.50
- Sortino Ratio: 0.62
- Win Rate: 51.19%
- Average Daily Return: 0.03%
- Best Day: 3.84%
- Worst Day: -4.21%
- Exposure: 100.00%
- Number of Trades: 0
- Trades Per Year: 0.00

## Research Critique

The strategy underperformed the buy-and-hold benchmark in total return. The strategy did not improve Sharpe ratio compared with the benchmark. The strategy had a smaller maximum drawdown than the benchmark, which suggests defensive behavior in this period. This result is for SPY, strategy Momentum (momentum), during period 2015_2017, from 2015-01-01 to 2017-01-01. Indicator warm-up data started from 2014-01-01, but performance metrics were calculated only inside the official period. This is not financial advice. The result should be treated as a research observation only. A robust strategy should not depend on one favorable market regime. Exposure, trade count, transaction costs, and drawdown behavior should be reviewed before treating the result as meaningful.

## Next Suggested Experiment

Compare this result with the same strategy across all periods and tickers. Focus on stability, exposure, trading frequency, drawdown control, and robustness rather than one best result.

## Risk Notes

- This result is based on historical data only.
- It does not guarantee future performance.
- Signals should be shifted before calculating returns.
- Transaction costs are included.
- The strategy should be compared against benchmark performance before being considered meaningful.
- Potential risks include look-ahead bias, data leakage, overfitting, survivorship bias, parameter mining, and regime dependence.
