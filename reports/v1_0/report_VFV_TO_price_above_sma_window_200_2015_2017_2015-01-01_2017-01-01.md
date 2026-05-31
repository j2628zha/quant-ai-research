# Experiment Report

## Strategy Information

- Strategy Name: Price Above SMA
- Strategy Version: 1.0
- Hypothesis: When price is above its long-term moving average, the asset may be in a favorable trend regime.

## Data

- Ticker: VFV.TO
- Date Range: 2015-01-01 to 2017-01-01
- Benchmark: Buy-and-Hold VFV.TO

## Parameters

- window: 200
- strategy_type: price_above_sma
- period_name: 2015_2017
- data_start_date: 2014-01-01
- warmup_months: 12
- use_cache: True
- cache_dir: data/raw
- force_download: False

- Transaction Cost Included: Yes
- Transaction Cost: 0.10%

## Strategy Metrics

- Total Return: 2.34%
- Annualized Return: 1.17%
- Annualized Volatility: 12.60%
- Sharpe Ratio: 0.09
- Maximum Drawdown: -21.39%
- Calmar Ratio: 0.05
- Sortino Ratio: 0.14
- Win Rate: 41.63%
- Average Daily Return: 0.01%
- Best Day: 2.39%
- Worst Day: -3.35%
- Exposure: 85.86%
- Number of Trades: 32
- Trades Per Year: 16.06

## Benchmark Metrics

- Total Return: 27.89%
- Annualized Return: 13.14%
- Annualized Volatility: 13.67%
- Sharpe Ratio: 0.96
- Maximum Drawdown: -11.05%
- Calmar Ratio: 1.19
- Sortino Ratio: 1.57
- Win Rate: 50.60%
- Average Daily Return: 0.06%
- Best Day: 3.56%
- Worst Day: -3.35%
- Exposure: 100.00%
- Number of Trades: 0
- Trades Per Year: 0.00

## Research Critique

The strategy underperformed the buy-and-hold benchmark in total return. The strategy did not improve Sharpe ratio compared with the benchmark. The strategy did not reduce maximum drawdown compared with the benchmark. This result is for VFV.TO, strategy Price Above SMA (price_above_sma), during period 2015_2017, from 2015-01-01 to 2017-01-01. Indicator warm-up data started from 2014-01-01, but performance metrics were calculated only inside the official period. This is not financial advice. The result should be treated as a research observation only. A robust strategy should not depend on one favorable market regime. Exposure, trade count, transaction costs, and drawdown behavior should be reviewed before treating the result as meaningful.

## Next Suggested Experiment

Compare this result with the same strategy across all periods and tickers. Focus on stability, exposure, trading frequency, drawdown control, and robustness rather than one best result.

## Risk Notes

- This result is based on historical data only.
- It does not guarantee future performance.
- Signals should be shifted before calculating returns.
- Transaction costs are included.
- The strategy should be compared against benchmark performance before being considered meaningful.
- Potential risks include look-ahead bias, data leakage, overfitting, survivorship bias, parameter mining, and regime dependence.
