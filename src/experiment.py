"""
experiment.py

v1.1 Experiment engine.

This version supports:
- multi-strategy experiments
- parameter_grid expansion
- parameter robustness testing
- warm-up support
- data caching
- detailed summary
- stability summary
- parameter robustness summary
"""

from collections import defaultdict
from itertools import product

import pandas as pd

from src.data_loader import download_price_data
from src.indicators import add_returns
from src.strategies import generate_signal_by_strategy
from src.backtester import run_backtest
from src.metrics import calculate_performance_metrics, print_metrics
from src.report import (
    plot_and_save_equity_curve,
    plot_and_save_drawdown_curve,
    save_experiment_report,
    save_summary_results,
)
from src.utils import safe_ticker_name, safe_strategy_name
from src.validation import get_warmup_start_date, filter_performance_period


# ============================================================
# Parameter grid expansion
# ============================================================

def expand_parameter_grid(strategy_config: dict) -> list[dict]:
    """
    Expand one strategy config into multiple concrete strategy configs.

    Supports:
    1. Fixed "parameters"
    2. Multiple combinations from "parameter_grid"

    Example
    -------
    parameter_grid = {
        "lookback_window": [20, 60, 120]
    }

    becomes:

    [
        {"parameters": {"lookback_window": 20}},
        {"parameters": {"lookback_window": 60}},
        {"parameters": {"lookback_window": 120}},
    ]
    """
    if "parameters" in strategy_config:
        return [strategy_config]

    if "parameter_grid" not in strategy_config:
        raise ValueError(
            "Each strategy_config must contain either 'parameters' or 'parameter_grid'."
        )

    parameter_grid = strategy_config["parameter_grid"]

    parameter_names = list(parameter_grid.keys())
    parameter_values = [parameter_grid[name] for name in parameter_names]

    expanded_configs = []

    for values in product(*parameter_values):
        parameters = dict(zip(parameter_names, values))

        if not is_valid_parameter_set(
            strategy_type=strategy_config["strategy_type"],
            parameters=parameters,
            parameter_constraints=strategy_config.get("parameter_constraints", {}),
        ):
            continue

        expanded_config = {
            "strategy_name": strategy_config["strategy_name"],
            "strategy_type": strategy_config["strategy_type"],
            "strategy_version": strategy_config["strategy_version"],
            "parameters": parameters,
            "hypothesis": strategy_config.get("hypothesis", "No hypothesis provided."),
        }

        expanded_configs.append(expanded_config)

    return expanded_configs


def expand_all_strategy_configs(strategy_configs: list[dict]) -> list[dict]:
    """
    Expand all strategy configs.
    """
    expanded_configs = []

    for strategy_config in strategy_configs:
        expanded_configs.extend(expand_parameter_grid(strategy_config))

    return expanded_configs


def is_valid_parameter_set(
    strategy_type: str,
    parameters: dict,
    parameter_constraints: dict,
) -> bool:
    """
    Validate parameter combinations.

    This prevents obviously invalid combinations such as:
    - short_window >= long_window
    - oversold_threshold >= exit_threshold
    """
    if parameter_constraints.get("short_less_than_long", False):
        short_window = parameters.get("short_window")
        long_window = parameters.get("long_window")

        if short_window is not None and long_window is not None:
            if short_window >= long_window:
                return False

    if parameter_constraints.get("oversold_less_than_exit", False):
        oversold_threshold = parameters.get("oversold_threshold")
        exit_threshold = parameters.get("exit_threshold")

        if oversold_threshold is not None and exit_threshold is not None:
            if oversold_threshold >= exit_threshold:
                return False

    return True


# ============================================================
# Research critique
# ============================================================

def generate_research_critique_text(
    ticker: str,
    strategy_name: str,
    strategy_type: str,
    period_name: str,
    start_date: str,
    end_date: str,
    data_start_date: str,
    strategy_metrics: dict,
    benchmark_metrics: dict,
) -> str:
    """
    Generate simple rule-based research critique.
    """
    critique_parts = []

    if strategy_metrics["Total Return"] > benchmark_metrics["Total Return"]:
        critique_parts.append(
            "The strategy achieved a higher total return than the buy-and-hold benchmark."
        )
    else:
        critique_parts.append(
            "The strategy underperformed the buy-and-hold benchmark in total return."
        )

    if strategy_metrics["Sharpe Ratio"] > benchmark_metrics["Sharpe Ratio"]:
        critique_parts.append(
            "The strategy achieved a higher Sharpe ratio than the benchmark, "
            "suggesting better risk-adjusted performance in this period."
        )
    else:
        critique_parts.append(
            "The strategy did not improve Sharpe ratio compared with the benchmark."
        )

    if strategy_metrics["Maximum Drawdown"] > benchmark_metrics["Maximum Drawdown"]:
        critique_parts.append(
            "The strategy had a smaller maximum drawdown than the benchmark, "
            "which suggests defensive behavior in this period."
        )
    else:
        critique_parts.append(
            "The strategy did not reduce maximum drawdown compared with the benchmark."
        )

    critique_parts.append(
        f"This result is for {ticker}, strategy {strategy_name} "
        f"({strategy_type}), during period {period_name}, from {start_date} to {end_date}."
    )

    critique_parts.append(
        f"Indicator warm-up data started from {data_start_date}, "
        "but performance metrics were calculated only inside the official period."
    )

    critique_parts.append(
        "This is not financial advice. The result should be treated as a research "
        "observation only. A robust strategy should not depend on one favorable "
        "market regime. Exposure, trade count, transaction costs, and drawdown "
        "behavior should be reviewed before treating the result as meaningful."
    )

    return " ".join(critique_parts)


# ============================================================
# Metrics
# ============================================================

def calculate_strategy_and_benchmark_metrics(
    results: pd.DataFrame,
    trading_days_per_year: int,
) -> tuple[dict, dict]:
    """
    Calculate strategy and benchmark metrics.
    """
    strategy_metrics = calculate_performance_metrics(
        returns=results["strategy_return"],
        equity_curve=results["strategy_equity"],
        trading_days_per_year=trading_days_per_year,
        position=results["position"],
        trade=results["trade"],
    )

    benchmark_position = results["benchmark_return"].notna().astype(int)
    benchmark_trade = benchmark_position.diff().abs().fillna(0)

    if not benchmark_trade.empty:
        benchmark_trade.iloc[0] = 0

    benchmark_metrics = calculate_performance_metrics(
        returns=results["benchmark_return"],
        equity_curve=results["benchmark_equity"],
        trading_days_per_year=trading_days_per_year,
        position=benchmark_position,
        trade=benchmark_trade,
    )

    return strategy_metrics, benchmark_metrics


# ============================================================
# Single experiment
# ============================================================

def run_single_strategy_experiment(
    ticker: str,
    strategy_config: dict,
    period: dict,
    transaction_cost: float,
    trading_days_per_year: int,
    warmup_months: int,
    output_dir: str,
    use_cache: bool,
    cache_dir: str,
    force_download: bool,
) -> dict:
    """
    Run one experiment for:
    - one ticker
    - one concrete strategy config
    - one period
    """
    strategy_name = strategy_config["strategy_name"]
    strategy_type = strategy_config["strategy_type"]
    strategy_version = strategy_config["strategy_version"]
    parameters = strategy_config["parameters"]
    hypothesis = strategy_config.get("hypothesis", "No hypothesis provided.")

    period_name = period["period_name"]
    start_date = period["start_date"]
    end_date = period["end_date"]

    data_start_date = get_warmup_start_date(
        performance_start_date=start_date,
        warmup_months=warmup_months,
    )

    print("\n" + "=" * 120)
    print(
        f"Running experiment: {ticker} | {strategy_type} | {parameters} "
        f"| period {period_name} | performance {start_date} to {end_date} "
        f"| data from {data_start_date}"
    )
    print("=" * 120)

    benchmark_name = f"Buy-and-Hold {ticker}"

    print("Loading data with warm-up...")
    data = download_price_data(
        ticker=ticker,
        start=data_start_date,
        end=end_date,
        use_cache=use_cache,
        cache_dir=cache_dir,
        force_download=force_download,
    )

    print("Adding base returns...")
    data = add_returns(data)

    print("Generating strategy signal...")
    data = generate_signal_by_strategy(
        data=data,
        strategy_type=strategy_type,
        parameters=parameters,
    )

    print("Running backtest on full warm-up dataset...")
    full_results = run_backtest(
        data=data,
        transaction_cost=transaction_cost,
    )

    print("Filtering to official performance period...")
    results = filter_performance_period(
        data=full_results,
        start_date=start_date,
        end_date=end_date,
    )

    results = results.dropna(subset=["daily_return"])

    print("Calculating metrics...")
    strategy_metrics, benchmark_metrics = calculate_strategy_and_benchmark_metrics(
        results=results,
        trading_days_per_year=trading_days_per_year,
    )

    print_metrics("Strategy Metrics", strategy_metrics)
    print_metrics("Benchmark Metrics", benchmark_metrics)

    safe_ticker = safe_ticker_name(ticker)
    safe_strategy = safe_strategy_name(strategy_type)
    parameter_label = build_parameter_label(parameters)

    chart_path = (
        f"{output_dir}/equity_curve_{safe_ticker}_"
        f"{safe_strategy}_{parameter_label}_"
        f"{period_name}_{start_date}_{end_date}.png"
    )

    drawdown_chart_path = (
        f"{output_dir}/drawdown_{safe_ticker}_"
        f"{safe_strategy}_{parameter_label}_"
        f"{period_name}_{start_date}_{end_date}.png"
    )

    report_path = (
        f"{output_dir}/report_{safe_ticker}_"
        f"{safe_strategy}_{parameter_label}_"
        f"{period_name}_{start_date}_{end_date}.md"
    )

    print("Saving charts...")
    plot_and_save_equity_curve(results, chart_path)
    plot_and_save_drawdown_curve(results, drawdown_chart_path)

    outperformed_total_return = (
        strategy_metrics["Total Return"] > benchmark_metrics["Total Return"]
    )

    outperformed_sharpe = (
        strategy_metrics["Sharpe Ratio"] > benchmark_metrics["Sharpe Ratio"]
    )

    reduced_drawdown = (
        strategy_metrics["Maximum Drawdown"] > benchmark_metrics["Maximum Drawdown"]
    )

    research_critique = generate_research_critique_text(
        ticker=ticker,
        strategy_name=strategy_name,
        strategy_type=strategy_type,
        period_name=period_name,
        start_date=start_date,
        end_date=end_date,
        data_start_date=data_start_date,
        strategy_metrics=strategy_metrics,
        benchmark_metrics=benchmark_metrics,
    )

    next_experiment = (
        "Compare this parameter set with nearby parameter values. "
        "A result is more credible if similar parameters also perform reasonably well. "
        "Avoid selecting only the best-looking parameter after seeing the results."
    )

    print("Saving experiment report...")

    report_parameters = {
        **parameters,
        "strategy_type": strategy_type,
        "period_name": period_name,
        "data_start_date": data_start_date,
        "warmup_months": warmup_months,
        "use_cache": use_cache,
        "cache_dir": cache_dir,
        "force_download": force_download,
    }

    save_experiment_report(
        output_path=report_path,
        strategy_name=strategy_name,
        strategy_version=strategy_version,
        hypothesis=hypothesis,
        ticker=ticker,
        start_date=start_date,
        end_date=end_date,
        parameters=report_parameters,
        benchmark=benchmark_name,
        transaction_cost=transaction_cost,
        strategy_metrics=strategy_metrics,
        benchmark_metrics=benchmark_metrics,
        ai_critique=research_critique,
        next_experiment=next_experiment,
    )

    print(f"Equity chart saved to: {chart_path}")
    print(f"Drawdown chart saved to: {drawdown_chart_path}")
    print(f"Report saved to: {report_path}")

    summary_row = {
        "period_name": period_name,
        "ticker": ticker,

        "strategy_name": strategy_name,
        "strategy_type": strategy_type,
        "strategy_version": strategy_version,
        "parameters": str(parameters),

        "data_start_date": data_start_date,
        "performance_start_date": start_date,
        "performance_end_date": end_date,
        "warmup_months": warmup_months,
        "transaction_cost": transaction_cost,
        "use_cache": use_cache,
        "cache_dir": cache_dir,
        "force_download": force_download,

        "strategy_total_return": strategy_metrics["Total Return"],
        "benchmark_total_return": benchmark_metrics["Total Return"],
        "strategy_annualized_return": strategy_metrics["Annualized Return"],
        "benchmark_annualized_return": benchmark_metrics["Annualized Return"],
        "strategy_annualized_volatility": strategy_metrics["Annualized Volatility"],
        "benchmark_annualized_volatility": benchmark_metrics["Annualized Volatility"],
        "strategy_sharpe_ratio": strategy_metrics["Sharpe Ratio"],
        "benchmark_sharpe_ratio": benchmark_metrics["Sharpe Ratio"],
        "strategy_max_drawdown": strategy_metrics["Maximum Drawdown"],
        "benchmark_max_drawdown": benchmark_metrics["Maximum Drawdown"],
        "strategy_win_rate": strategy_metrics["Win Rate"],
        "benchmark_win_rate": benchmark_metrics["Win Rate"],

        "strategy_calmar_ratio": strategy_metrics["Calmar Ratio"],
        "benchmark_calmar_ratio": benchmark_metrics["Calmar Ratio"],
        "strategy_sortino_ratio": strategy_metrics["Sortino Ratio"],
        "benchmark_sortino_ratio": benchmark_metrics["Sortino Ratio"],
        "strategy_average_daily_return": strategy_metrics["Average Daily Return"],
        "benchmark_average_daily_return": benchmark_metrics["Average Daily Return"],
        "strategy_best_day": strategy_metrics["Best Day"],
        "benchmark_best_day": benchmark_metrics["Best Day"],
        "strategy_worst_day": strategy_metrics["Worst Day"],
        "benchmark_worst_day": benchmark_metrics["Worst Day"],

        "strategy_exposure": strategy_metrics["Exposure"],
        "benchmark_exposure": benchmark_metrics["Exposure"],
        "strategy_number_of_trades": strategy_metrics["Number of Trades"],
        "benchmark_number_of_trades": benchmark_metrics["Number of Trades"],
        "strategy_trades_per_year": strategy_metrics["Trades Per Year"],
        "benchmark_trades_per_year": benchmark_metrics["Trades Per Year"],

        "outperformed_total_return": outperformed_total_return,
        "outperformed_sharpe": outperformed_sharpe,
        "reduced_drawdown": reduced_drawdown,

        "chart_path": chart_path,
        "drawdown_chart_path": drawdown_chart_path,
        "report_path": report_path,
    }

    # Add individual parameter columns to make CSV filtering easier.
    for parameter_name, parameter_value in parameters.items():
        summary_row[f"param_{parameter_name}"] = parameter_value

    return summary_row


# ============================================================
# Summary helpers
# ============================================================

def build_parameter_label(parameters: dict) -> str:
    """
    Build file-safe parameter label.
    """
    parts = []

    for key, value in parameters.items():
        safe_key = str(key).replace(" ", "_")
        safe_value = str(value).replace(".", "p").replace(" ", "_")
        parts.append(f"{safe_key}_{safe_value}")

    return "_".join(parts)


def average_metric(rows: list[dict], key: str) -> float:
    """
    Average metric while ignoring missing values.
    """
    values = []

    for row in rows:
        value = row.get(key)

        if pd.notna(value):
            values.append(value)

    if not values:
        return float("nan")

    return sum(values) / len(values)


def build_stability_summary(
    summary_rows: list,
) -> list:
    """
    Build stability summary grouped by ticker, strategy_type, and parameters.
    """
    grouped_results = defaultdict(list)

    for row in summary_rows:
        key = (
            row["ticker"],
            row["strategy_type"],
            row["parameters"],
        )
        grouped_results[key].append(row)

    stability_rows = []

    for (ticker, strategy_type, parameters), rows in grouped_results.items():
        total_periods = len(rows)

        sharpe_outperform_count = sum(
            1 for row in rows if row["outperformed_sharpe"]
        )

        return_outperform_count = sum(
            1 for row in rows if row["outperformed_total_return"]
        )

        drawdown_reduction_count = sum(
            1 for row in rows if row["reduced_drawdown"]
        )

        first_row = rows[0]

        stability_row = {
            "ticker": ticker,
            "strategy_name": first_row["strategy_name"],
            "strategy_type": strategy_type,
            "strategy_version": first_row["strategy_version"],
            "parameters": parameters,
            "total_periods": total_periods,

            "sharpe_outperform_count": sharpe_outperform_count,
            "return_outperform_count": return_outperform_count,
            "drawdown_reduction_count": drawdown_reduction_count,

            "sharpe_stability_score": sharpe_outperform_count / total_periods,
            "return_stability_score": return_outperform_count / total_periods,
            "drawdown_stability_score": drawdown_reduction_count / total_periods,

            "avg_strategy_sharpe": average_metric(rows, "strategy_sharpe_ratio"),
            "avg_benchmark_sharpe": average_metric(rows, "benchmark_sharpe_ratio"),
            "avg_strategy_total_return": average_metric(rows, "strategy_total_return"),
            "avg_benchmark_total_return": average_metric(rows, "benchmark_total_return"),
            "avg_strategy_max_drawdown": average_metric(rows, "strategy_max_drawdown"),
            "avg_benchmark_max_drawdown": average_metric(rows, "benchmark_max_drawdown"),
            "avg_strategy_exposure": average_metric(rows, "strategy_exposure"),
            "avg_strategy_trades_per_year": average_metric(rows, "strategy_trades_per_year"),
            "avg_strategy_number_of_trades": average_metric(rows, "strategy_number_of_trades"),
            "avg_strategy_calmar_ratio": average_metric(rows, "strategy_calmar_ratio"),
            "avg_benchmark_calmar_ratio": average_metric(rows, "benchmark_calmar_ratio"),
            "avg_strategy_sortino_ratio": average_metric(rows, "strategy_sortino_ratio"),
            "avg_benchmark_sortino_ratio": average_metric(rows, "benchmark_sortino_ratio"),
        }

        # Copy parameter columns to stability summary.
        for key, value in first_row.items():
            if key.startswith("param_"):
                stability_row[key] = value

        stability_rows.append(stability_row)

    stability_rows = sorted(
        stability_rows,
        key=lambda row: (
            row["sharpe_stability_score"],
            row["return_stability_score"],
            row["drawdown_stability_score"],
            row["avg_strategy_sharpe"],
        ),
        reverse=True,
    )

    return stability_rows


def build_parameter_robustness_summary(
    stability_rows: list,
) -> list:
    """
    Build parameter robustness summary grouped by ticker and strategy type.

    This answers:
    - For each ticker/strategy type, how many parameter sets were tested?
    - How many parameter sets have reasonable stability?
    - What is the average performance across parameter sets?

    This helps avoid choosing only the best-looking parameter.
    """
    grouped_results = defaultdict(list)

    for row in stability_rows:
        key = (
            row["ticker"],
            row["strategy_type"],
        )
        grouped_results[key].append(row)

    robustness_rows = []

    for (ticker, strategy_type), rows in grouped_results.items():
        total_parameter_sets = len(rows)

        parameter_sets_with_positive_sharpe_stability = sum(
            1 for row in rows if row["sharpe_stability_score"] > 0
        )

        parameter_sets_with_positive_return_stability = sum(
            1 for row in rows if row["return_stability_score"] > 0
        )

        parameter_sets_with_drawdown_reduction = sum(
            1 for row in rows if row["drawdown_stability_score"] > 0
        )

        parameter_sets_with_strong_drawdown_reduction = sum(
            1 for row in rows if row["drawdown_stability_score"] >= 0.8
        )

        avg_sharpe_stability = average_metric(rows, "sharpe_stability_score")
        avg_return_stability = average_metric(rows, "return_stability_score")
        avg_drawdown_stability = average_metric(rows, "drawdown_stability_score")

        avg_strategy_sharpe_across_params = average_metric(rows, "avg_strategy_sharpe")
        avg_benchmark_sharpe_across_params = average_metric(rows, "avg_benchmark_sharpe")

        avg_strategy_return_across_params = average_metric(rows, "avg_strategy_total_return")
        avg_benchmark_return_across_params = average_metric(rows, "avg_benchmark_total_return")

        avg_strategy_drawdown_across_params = average_metric(rows, "avg_strategy_max_drawdown")
        avg_benchmark_drawdown_across_params = average_metric(rows, "avg_benchmark_max_drawdown")

        best_by_sharpe = max(
            rows,
            key=lambda row: (
                row["sharpe_stability_score"],
                row["avg_strategy_sharpe"],
            ),
        )

        best_by_return = max(
            rows,
            key=lambda row: (
                row["return_stability_score"],
                row["avg_strategy_total_return"],
            ),
        )

        best_by_drawdown = max(
            rows,
            key=lambda row: (
                row["drawdown_stability_score"],
                row["avg_strategy_max_drawdown"],
            ),
        )

        robustness_row = {
            "ticker": ticker,
            "strategy_type": strategy_type,
            "total_parameter_sets": total_parameter_sets,

            "parameter_sets_with_positive_sharpe_stability": (
                parameter_sets_with_positive_sharpe_stability
            ),
            "parameter_sets_with_positive_return_stability": (
                parameter_sets_with_positive_return_stability
            ),
            "parameter_sets_with_drawdown_reduction": (
                parameter_sets_with_drawdown_reduction
            ),
            "parameter_sets_with_strong_drawdown_reduction": (
                parameter_sets_with_strong_drawdown_reduction
            ),

            "avg_sharpe_stability_across_params": avg_sharpe_stability,
            "avg_return_stability_across_params": avg_return_stability,
            "avg_drawdown_stability_across_params": avg_drawdown_stability,

            "avg_strategy_sharpe_across_params": avg_strategy_sharpe_across_params,
            "avg_benchmark_sharpe_across_params": avg_benchmark_sharpe_across_params,
            "avg_strategy_return_across_params": avg_strategy_return_across_params,
            "avg_benchmark_return_across_params": avg_benchmark_return_across_params,
            "avg_strategy_drawdown_across_params": avg_strategy_drawdown_across_params,
            "avg_benchmark_drawdown_across_params": avg_benchmark_drawdown_across_params,

            "best_parameters_by_sharpe": best_by_sharpe["parameters"],
            "best_sharpe_stability_score": best_by_sharpe["sharpe_stability_score"],
            "best_avg_strategy_sharpe": best_by_sharpe["avg_strategy_sharpe"],

            "best_parameters_by_return": best_by_return["parameters"],
            "best_return_stability_score": best_by_return["return_stability_score"],
            "best_avg_strategy_return": best_by_return["avg_strategy_total_return"],

            "best_parameters_by_drawdown": best_by_drawdown["parameters"],
            "best_drawdown_stability_score": best_by_drawdown["drawdown_stability_score"],
            "best_avg_strategy_drawdown": best_by_drawdown["avg_strategy_max_drawdown"],
        }

        robustness_rows.append(robustness_row)

    robustness_rows = sorted(
        robustness_rows,
        key=lambda row: (
            row["avg_sharpe_stability_across_params"],
            row["avg_return_stability_across_params"],
            row["avg_drawdown_stability_across_params"],
            row["avg_strategy_sharpe_across_params"],
        ),
        reverse=True,
    )

    return robustness_rows


def print_stability_summary(stability_rows: list) -> None:
    """
    Print stability summary.
    """
    print("\n" + "=" * 120)
    print("STABILITY SUMMARY")
    print("=" * 120)

    for row in stability_rows[:30]:
        print(
            f"{row['ticker']} | {row['strategy_type']} | {row['parameters']} | "
            f"Sharpe Stability: {row['sharpe_stability_score']:.0%} "
            f"({row['sharpe_outperform_count']}/{row['total_periods']}) | "
            f"Return Stability: {row['return_stability_score']:.0%} "
            f"({row['return_outperform_count']}/{row['total_periods']}) | "
            f"Drawdown Stability: {row['drawdown_stability_score']:.0%} "
            f"({row['drawdown_reduction_count']}/{row['total_periods']}) | "
            f"Avg Strategy Sharpe: {row['avg_strategy_sharpe']:.2f} | "
            f"Avg Benchmark Sharpe: {row['avg_benchmark_sharpe']:.2f} | "
            f"Avg Exposure: {row['avg_strategy_exposure']:.2%} | "
            f"Avg Trades/Year: {row['avg_strategy_trades_per_year']:.2f}"
        )

    if len(stability_rows) > 30:
        print(f"... Showing top 30 of {len(stability_rows)} parameter sets.")


def print_parameter_robustness_summary(robustness_rows: list) -> None:
    """
    Print parameter robustness summary.
    """
    print("\n" + "=" * 120)
    print("PARAMETER ROBUSTNESS SUMMARY")
    print("=" * 120)

    for row in robustness_rows:
        print(
            f"{row['ticker']} | {row['strategy_type']} | "
            f"Parameter Sets: {row['total_parameter_sets']} | "
            f"Avg Sharpe Stability: {row['avg_sharpe_stability_across_params']:.0%} | "
            f"Avg Return Stability: {row['avg_return_stability_across_params']:.0%} | "
            f"Avg Drawdown Stability: {row['avg_drawdown_stability_across_params']:.0%} | "
            f"Best Sharpe Params: {row['best_parameters_by_sharpe']}"
        )


# ============================================================
# Main runner
# ============================================================

def run_multi_strategy_experiments(config: dict) -> None:
    """
    Run all multi-strategy, multi-period, parameter-grid experiments.
    """
    summary_rows = []

    tickers = config["tickers"]
    raw_strategy_configs = config["strategy_configs"]
    periods = config["periods"]

    strategy_configs = expand_all_strategy_configs(raw_strategy_configs)

    transaction_cost = config["transaction_cost"]
    trading_days_per_year = config["trading_days_per_year"]
    warmup_months = config["warmup_months"]

    output_dir = config["output_dir"]

    use_cache = config.get("use_cache", True)
    cache_dir = config.get("cache_dir", "data/raw")
    force_download = config.get("force_download", False)

    total_experiments = len(tickers) * len(strategy_configs) * len(periods)

    print("\n" + "=" * 120)
    print("STARTING v1.1 PARAMETER ROBUSTNESS RUN")
    print("=" * 120)
    print(f"Tickers: {len(tickers)}")
    print(f"Expanded strategy parameter sets: {len(strategy_configs)}")
    print(f"Periods: {len(periods)}")
    print(f"Total experiments: {total_experiments}")
    print(f"Output directory: {output_dir}")
    print("=" * 120)

    for ticker in tickers:
        for strategy_config in strategy_configs:
            for period in periods:
                summary_row = run_single_strategy_experiment(
                    ticker=ticker,
                    strategy_config=strategy_config,
                    period=period,
                    transaction_cost=transaction_cost,
                    trading_days_per_year=trading_days_per_year,
                    warmup_months=warmup_months,
                    output_dir=output_dir,
                    use_cache=use_cache,
                    cache_dir=cache_dir,
                    force_download=force_download,
                )

                summary_rows.append(summary_row)

    detailed_summary_path = f"{output_dir}/summary_multi_strategy_results.csv"

    print("\n" + "=" * 120)
    print("Saving detailed multi-strategy summary results...")
    save_summary_results(summary_rows, detailed_summary_path)

    stability_rows = build_stability_summary(summary_rows)

    stability_summary_path = f"{output_dir}/stability_summary.csv"

    print("Saving stability summary results...")
    save_summary_results(stability_rows, stability_summary_path)

    robustness_rows = build_parameter_robustness_summary(stability_rows)

    parameter_robustness_path = f"{output_dir}/parameter_robustness_summary.csv"

    print("Saving parameter robustness summary results...")
    save_summary_results(robustness_rows, parameter_robustness_path)

    print_stability_summary(stability_rows)
    print_parameter_robustness_summary(robustness_rows)

    print(f"\nDetailed summary saved to: {detailed_summary_path}")
    print(f"Stability summary saved to: {stability_summary_path}")
    print(f"Parameter robustness summary saved to: {parameter_robustness_path}")
    print("\nv1.1 parameter robustness run completed.")