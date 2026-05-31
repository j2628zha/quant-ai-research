"""
metrics.py

Performance metrics for strategy evaluation.
"""

import numpy as np
import pandas as pd


def calculate_total_return(equity_curve: pd.Series) -> float:
    """
    Calculate total return from equity curve.
    """
    equity_curve = equity_curve.dropna()

    if equity_curve.empty:
        return np.nan

    return equity_curve.iloc[-1] / equity_curve.iloc[0] - 1


def calculate_annualized_return(
    total_return: float,
    num_periods: int,
    periods_per_year: int = 252,
) -> float:
    """
    Calculate annualized return.
    """
    if num_periods <= 0:
        return np.nan

    num_years = num_periods / periods_per_year

    if num_years <= 0:
        return np.nan

    if 1 + total_return <= 0:
        return np.nan

    return (1 + total_return) ** (1 / num_years) - 1


def calculate_annualized_volatility(
    returns: pd.Series,
    periods_per_year: int = 252,
) -> float:
    """
    Calculate annualized volatility.
    """
    returns = returns.dropna()

    if returns.empty:
        return np.nan

    return returns.std() * np.sqrt(periods_per_year)


def calculate_sharpe_ratio(
    annualized_return: float,
    annualized_volatility: float,
    risk_free_rate: float = 0.0,
) -> float:
    """
    Calculate Sharpe ratio.
    """
    if annualized_volatility == 0 or np.isnan(annualized_volatility):
        return np.nan

    return (annualized_return - risk_free_rate) / annualized_volatility


def calculate_max_drawdown(equity_curve: pd.Series) -> float:
    """
    Calculate maximum drawdown.
    """
    equity_curve = equity_curve.dropna()

    if equity_curve.empty:
        return np.nan

    running_max = equity_curve.cummax()
    drawdown = equity_curve / running_max - 1

    return drawdown.min()


def calculate_calmar_ratio(
    annualized_return: float,
    max_drawdown: float,
) -> float:
    """
    Calculate Calmar ratio.
    """
    if max_drawdown == 0 or np.isnan(max_drawdown):
        return np.nan

    return annualized_return / abs(max_drawdown)


def calculate_sortino_ratio(
    returns: pd.Series,
    annualized_return: float,
    periods_per_year: int = 252,
    risk_free_rate: float = 0.0,
) -> float:
    """
    Calculate Sortino ratio.
    """
    returns = returns.dropna()
    downside_returns = returns[returns < 0]

    if downside_returns.empty:
        return np.nan

    downside_volatility = downside_returns.std() * np.sqrt(periods_per_year)

    if downside_volatility == 0 or np.isnan(downside_volatility):
        return np.nan

    return (annualized_return - risk_free_rate) / downside_volatility


def calculate_win_rate(returns: pd.Series) -> float:
    """
    Calculate daily win rate.
    """
    returns = returns.dropna()

    if returns.empty:
        return np.nan

    return (returns > 0).mean()


def calculate_best_day(returns: pd.Series) -> float:
    """
    Calculate best daily return.
    """
    returns = returns.dropna()

    if returns.empty:
        return np.nan

    return returns.max()


def calculate_worst_day(returns: pd.Series) -> float:
    """
    Calculate worst daily return.
    """
    returns = returns.dropna()

    if returns.empty:
        return np.nan

    return returns.min()


def calculate_average_daily_return(returns: pd.Series) -> float:
    """
    Calculate average daily return.
    """
    returns = returns.dropna()

    if returns.empty:
        return np.nan

    return returns.mean()


def calculate_exposure(position: pd.Series) -> float:
    """
    Calculate market exposure.
    """
    position = position.dropna()

    if position.empty:
        return np.nan

    return (position != 0).mean()


def calculate_number_of_trades(trade: pd.Series) -> int:
    """
    Calculate number of position changes.
    """
    trade = trade.dropna()

    if trade.empty:
        return 0

    return int((trade > 0).sum())


def calculate_average_trade_frequency(
    number_of_trades: int,
    num_periods: int,
    periods_per_year: int = 252,
) -> float:
    """
    Calculate average trades per year.
    """
    if num_periods <= 0:
        return np.nan

    num_years = num_periods / periods_per_year

    if num_years <= 0:
        return np.nan

    return number_of_trades / num_years


def calculate_performance_metrics(
    returns: pd.Series,
    equity_curve: pd.Series,
    trading_days_per_year: int = 252,
    position: pd.Series | None = None,
    trade: pd.Series | None = None,
    risk_free_rate: float = 0.0,
) -> dict:
    """
    Calculate standard performance metrics.
    """
    returns = returns.dropna()
    equity_curve = equity_curve.dropna()

    total_return = calculate_total_return(equity_curve)

    annualized_return = calculate_annualized_return(
        total_return=total_return,
        num_periods=len(returns),
        periods_per_year=trading_days_per_year,
    )

    annualized_volatility = calculate_annualized_volatility(
        returns=returns,
        periods_per_year=trading_days_per_year,
    )

    sharpe_ratio = calculate_sharpe_ratio(
        annualized_return=annualized_return,
        annualized_volatility=annualized_volatility,
        risk_free_rate=risk_free_rate,
    )

    max_drawdown = calculate_max_drawdown(equity_curve)

    calmar_ratio = calculate_calmar_ratio(
        annualized_return=annualized_return,
        max_drawdown=max_drawdown,
    )

    sortino_ratio = calculate_sortino_ratio(
        returns=returns,
        annualized_return=annualized_return,
        periods_per_year=trading_days_per_year,
        risk_free_rate=risk_free_rate,
    )

    win_rate = calculate_win_rate(returns)

    average_daily_return = calculate_average_daily_return(returns)
    best_day = calculate_best_day(returns)
    worst_day = calculate_worst_day(returns)

    exposure = np.nan
    number_of_trades = np.nan
    trades_per_year = np.nan

    if position is not None:
        exposure = calculate_exposure(position)

    if trade is not None:
        number_of_trades = calculate_number_of_trades(trade)
        trades_per_year = calculate_average_trade_frequency(
            number_of_trades=number_of_trades,
            num_periods=len(returns),
            periods_per_year=trading_days_per_year,
        )

    return {
        "Total Return": total_return,
        "Annualized Return": annualized_return,
        "Annualized Volatility": annualized_volatility,
        "Sharpe Ratio": sharpe_ratio,
        "Maximum Drawdown": max_drawdown,
        "Calmar Ratio": calmar_ratio,
        "Sortino Ratio": sortino_ratio,
        "Win Rate": win_rate,
        "Average Daily Return": average_daily_return,
        "Best Day": best_day,
        "Worst Day": worst_day,
        "Exposure": exposure,
        "Number of Trades": number_of_trades,
        "Trades Per Year": trades_per_year,
    }


def print_metrics(title: str, metrics: dict) -> None:
    """
    Print metrics in readable format.
    """
    print(f"\n===== {title} =====")

    percent_metrics = {
        "Total Return",
        "Annualized Return",
        "Annualized Volatility",
        "Maximum Drawdown",
        "Win Rate",
        "Average Daily Return",
        "Best Day",
        "Worst Day",
        "Exposure",
    }

    ratio_metrics = {
        "Sharpe Ratio",
        "Calmar Ratio",
        "Sortino Ratio",
        "Trades Per Year",
    }

    integer_metrics = {
        "Number of Trades",
    }

    for key, value in metrics.items():
        if value is None or pd.isna(value):
            print(f"{key}: N/A")
        elif key in percent_metrics:
            print(f"{key}: {value:.2%}")
        elif key in ratio_metrics:
            print(f"{key}: {value:.2f}")
        elif key in integer_metrics:
            print(f"{key}: {int(value)}")
        else:
            print(f"{key}: {value}")