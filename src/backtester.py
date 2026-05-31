"""
backtester.py

Backtesting engine for the quant research platform.

This module converts signals into positions and calculates:
- strategy returns
- benchmark returns
- transaction costs
- equity curves
- drawdowns
- trade markers
"""

import pandas as pd


def calculate_drawdown_from_equity(equity_curve: pd.Series) -> pd.Series:
    """
    Calculate drawdown series from an equity curve.
    """
    running_max = equity_curve.cummax()
    drawdown = equity_curve / running_max - 1

    return drawdown


def prepare_position(
    data: pd.DataFrame,
    signal_column: str = "signal",
    position_column: str = "position",
    shift_signal: bool = True,
) -> pd.DataFrame:
    """
    Prepare position from signal.
    """
    df = data.copy()

    if signal_column not in df.columns:
        raise ValueError(f"Missing signal column: {signal_column}")

    if shift_signal:
        df[position_column] = df[signal_column].shift(1)
    else:
        df[position_column] = df[signal_column]

    df[position_column] = df[position_column].fillna(0)

    return df


def run_backtest(
    data: pd.DataFrame,
    transaction_cost: float,
    return_column: str = "daily_return",
    signal_column: str = "signal",
    position_column: str = "position",
    shift_signal: bool = False,
) -> pd.DataFrame:
    """
    Run a simple long/cash or long/short backtest.

    Current convention:
    - strategy functions already create shifted position
    - therefore shift_signal=False by default
    """
    df = data.copy()

    if return_column not in df.columns:
        raise ValueError(f"Missing return column: {return_column}")

    if position_column not in df.columns:
        df = prepare_position(
            data=df,
            signal_column=signal_column,
            position_column=position_column,
            shift_signal=shift_signal,
        )
    else:
        df[position_column] = df[position_column].fillna(0)

    df["position"] = df[position_column]

    df["benchmark_return"] = df[return_column]
    df["strategy_return_before_cost"] = df["position"] * df[return_column]

    df["position_change"] = df["position"].diff().fillna(0)
    df["trade"] = df["position_change"].abs()

    df["buy_trade"] = (df["position_change"] > 0).astype(int)
    df["sell_trade"] = (df["position_change"] < 0).astype(int)

    df["cost"] = df["trade"] * transaction_cost
    df["strategy_return"] = df["strategy_return_before_cost"] - df["cost"]

    df["strategy_equity"] = (1 + df["strategy_return"].fillna(0)).cumprod()
    df["benchmark_equity"] = (1 + df["benchmark_return"].fillna(0)).cumprod()

    df["strategy_drawdown"] = calculate_drawdown_from_equity(df["strategy_equity"])
    df["benchmark_drawdown"] = calculate_drawdown_from_equity(df["benchmark_equity"])

    df["is_in_market"] = (df["position"] != 0).astype(int)
    df["cumulative_cost"] = df["cost"].fillna(0).cumsum()
    df["cumulative_trades"] = (df["trade"] > 0).astype(int).cumsum()

    return df