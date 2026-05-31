"""
report.py

Reporting utilities for the quant research platform.

This module handles:
- saving equity curve charts
- saving drawdown charts
- saving experiment markdown reports
- saving summary CSV files
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from src.utils import ensure_parent_directory_exists


def plot_and_save_equity_curve(
    data: pd.DataFrame,
    output_path: str,
    title: str = "Strategy vs Buy-and-Hold Equity Curve",
) -> None:
    """
    Plot and save strategy vs benchmark equity curve.
    """
    required_columns = {"strategy_equity", "benchmark_equity"}

    missing_columns = required_columns - set(data.columns)
    if missing_columns:
        raise ValueError(f"Missing required columns for equity curve plot: {missing_columns}")

    ensure_parent_directory_exists(output_path)

    plt.figure(figsize=(12, 6))
    plt.plot(data.index, data["strategy_equity"], label="Strategy")
    plt.plot(data.index, data["benchmark_equity"], label="Buy-and-Hold Benchmark")
    plt.title(title)
    plt.xlabel("Date")
    plt.ylabel("Equity")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    plt.savefig(output_path)
    plt.close()


def plot_and_save_drawdown_curve(
    data: pd.DataFrame,
    output_path: str,
    title: str = "Strategy vs Benchmark Drawdown",
) -> None:
    """
    Plot and save strategy vs benchmark drawdown curve.
    """
    required_columns = {"strategy_drawdown", "benchmark_drawdown"}

    missing_columns = required_columns - set(data.columns)
    if missing_columns:
        raise ValueError(f"Missing required columns for drawdown plot: {missing_columns}")

    ensure_parent_directory_exists(output_path)

    plt.figure(figsize=(12, 6))
    plt.plot(data.index, data["strategy_drawdown"], label="Strategy Drawdown")
    plt.plot(data.index, data["benchmark_drawdown"], label="Benchmark Drawdown")
    plt.title(title)
    plt.xlabel("Date")
    plt.ylabel("Drawdown")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    plt.savefig(output_path)
    plt.close()


def format_metric(value: float, is_ratio: bool = False) -> str:
    """
    Format metric values for report.
    """
    if value is None or pd.isna(value):
        return "N/A"

    if is_ratio:
        return f"{value:.2f}"

    return f"{value:.2%}"


def save_experiment_report(
    output_path: str,
    strategy_name: str,
    strategy_version: str,
    hypothesis: str,
    ticker: str,
    start_date: str,
    end_date: str,
    parameters: dict,
    benchmark: str,
    transaction_cost: float,
    strategy_metrics: dict,
    benchmark_metrics: dict,
    ai_critique: str,
    next_experiment: str,
) -> None:
    """
    Save markdown experiment report.
    """
    ensure_parent_directory_exists(output_path)

    report_text = f"""# Experiment Report

## Strategy Information

- Strategy Name: {strategy_name}
- Strategy Version: {strategy_version}
- Hypothesis: {hypothesis}

## Data

- Ticker: {ticker}
- Date Range: {start_date} to {end_date}
- Benchmark: {benchmark}

## Parameters

{format_parameters_for_report(parameters)}

- Transaction Cost Included: Yes
- Transaction Cost: {transaction_cost:.2%}

## Strategy Metrics

- Total Return: {format_metric(strategy_metrics.get("Total Return"))}
- Annualized Return: {format_metric(strategy_metrics.get("Annualized Return"))}
- Annualized Volatility: {format_metric(strategy_metrics.get("Annualized Volatility"))}
- Sharpe Ratio: {format_metric(strategy_metrics.get("Sharpe Ratio"), is_ratio=True)}
- Maximum Drawdown: {format_metric(strategy_metrics.get("Maximum Drawdown"))}
- Calmar Ratio: {format_metric(strategy_metrics.get("Calmar Ratio"), is_ratio=True)}
- Sortino Ratio: {format_metric(strategy_metrics.get("Sortino Ratio"), is_ratio=True)}
- Win Rate: {format_metric(strategy_metrics.get("Win Rate"))}
- Average Daily Return: {format_metric(strategy_metrics.get("Average Daily Return"))}
- Best Day: {format_metric(strategy_metrics.get("Best Day"))}
- Worst Day: {format_metric(strategy_metrics.get("Worst Day"))}
- Exposure: {format_metric(strategy_metrics.get("Exposure"))}
- Number of Trades: {strategy_metrics.get("Number of Trades", "N/A")}
- Trades Per Year: {format_metric(strategy_metrics.get("Trades Per Year"), is_ratio=True)}

## Benchmark Metrics

- Total Return: {format_metric(benchmark_metrics.get("Total Return"))}
- Annualized Return: {format_metric(benchmark_metrics.get("Annualized Return"))}
- Annualized Volatility: {format_metric(benchmark_metrics.get("Annualized Volatility"))}
- Sharpe Ratio: {format_metric(benchmark_metrics.get("Sharpe Ratio"), is_ratio=True)}
- Maximum Drawdown: {format_metric(benchmark_metrics.get("Maximum Drawdown"))}
- Calmar Ratio: {format_metric(benchmark_metrics.get("Calmar Ratio"), is_ratio=True)}
- Sortino Ratio: {format_metric(benchmark_metrics.get("Sortino Ratio"), is_ratio=True)}
- Win Rate: {format_metric(benchmark_metrics.get("Win Rate"))}
- Average Daily Return: {format_metric(benchmark_metrics.get("Average Daily Return"))}
- Best Day: {format_metric(benchmark_metrics.get("Best Day"))}
- Worst Day: {format_metric(benchmark_metrics.get("Worst Day"))}
- Exposure: {format_metric(benchmark_metrics.get("Exposure"))}
- Number of Trades: {benchmark_metrics.get("Number of Trades", "N/A")}
- Trades Per Year: {format_metric(benchmark_metrics.get("Trades Per Year"), is_ratio=True)}

## Research Critique

{ai_critique}

## Next Suggested Experiment

{next_experiment}

## Risk Notes

- This result is based on historical data only.
- It does not guarantee future performance.
- Signals should be shifted before calculating returns.
- Transaction costs are included.
- The strategy should be compared against benchmark performance before being considered meaningful.
- Potential risks include look-ahead bias, data leakage, overfitting, survivorship bias, parameter mining, and regime dependence.
"""

    Path(output_path).write_text(report_text, encoding="utf-8")


def format_parameters_for_report(parameters: dict) -> str:
    """
    Format parameters as markdown bullet list.
    """
    lines = []

    for key, value in parameters.items():
        lines.append(f"- {key}: {value}")

    return "\n".join(lines)


def save_summary_results(summary_rows: list, output_path: str) -> None:
    """
    Save summary results to CSV.
    """
    ensure_parent_directory_exists(output_path)

    summary_df = pd.DataFrame(summary_rows)
    summary_df.to_csv(output_path, index=False)


def save_dataframe(data: pd.DataFrame, output_path: str) -> None:
    """
    Save DataFrame to CSV.
    """
    ensure_parent_directory_exists(output_path)
    data.to_csv(output_path)