"""
strategies.py

Signal generation functions.

This module converts indicators/features into trading signals.

Current signal convention:
- 1 = long
- 0 = cash
- -1 = short, reserved for future use

The backtester handles position shifting to avoid look-ahead bias when needed.
"""

import numpy as np
import pandas as pd

from src.indicators import (
    add_returns,
    add_sma,
    add_rsi,
    add_rolling_return,
    add_rolling_volatility,
)


def generate_ma_crossover_signal(
    data: pd.DataFrame,
    short_window: int,
    long_window: int,
) -> pd.DataFrame:
    """
    Generate moving average crossover signal.

    Signal:
    - 1 when SMA_short > SMA_long
    - 0 otherwise
    """
    df = data.copy()

    short_col = f"SMA_{short_window}"
    long_col = f"SMA_{long_window}"

    if short_col not in df.columns:
        df = add_sma(df, short_window)

    if long_col not in df.columns:
        df = add_sma(df, long_window)

    df["signal"] = np.where(df[short_col] > df[long_col], 1, 0)
    df["position"] = df["signal"].shift(1).fillna(0)

    return df


def generate_price_above_sma_signal(
    data: pd.DataFrame,
    window: int,
) -> pd.DataFrame:
    """
    Generate price above SMA signal.

    Signal:
    - 1 when price > SMA_window
    - 0 otherwise
    """
    df = data.copy()

    if "daily_return" not in df.columns:
        df = add_returns(df)

    sma_col = f"SMA_{window}"

    if sma_col not in df.columns:
        df = add_sma(df, window)

    df["signal"] = np.where(df["price"] > df[sma_col], 1, 0)
    df["position"] = df["signal"].shift(1).fillna(0)

    return df


def generate_rsi_mean_reversion_signal(
    data: pd.DataFrame,
    rsi_window: int = 14,
    oversold_threshold: float = 30,
    exit_threshold: float = 50,
) -> pd.DataFrame:
    """
    Generate RSI mean reversion signal.

    Logic:
    - Enter long when RSI < oversold_threshold.
    - Stay long until RSI > exit_threshold.
    - Otherwise remain in cash.

    This uses a simple state machine to avoid immediate exit after one day.
    """
    df = data.copy()

    if "daily_return" not in df.columns:
        df = add_returns(df)

    rsi_col = f"RSI_{rsi_window}"

    if rsi_col not in df.columns:
        df = add_rsi(df, rsi_window)

    signal = []
    in_position = False

    for _, row in df.iterrows():
        rsi_value = row[rsi_col]

        if pd.isna(rsi_value):
            signal.append(0)
            continue

        if not in_position and rsi_value < oversold_threshold:
            in_position = True

        elif in_position and rsi_value > exit_threshold:
            in_position = False

        signal.append(1 if in_position else 0)

    df["signal"] = signal
    df["position"] = df["signal"].shift(1).fillna(0)

    return df


def generate_momentum_signal(
    data: pd.DataFrame,
    lookback_window: int = 120,
) -> pd.DataFrame:
    """
    Generate momentum signal.

    Signal:
    - 1 when rolling return over lookback_window is positive
    - 0 otherwise
    """
    df = data.copy()

    if "daily_return" not in df.columns:
        df = add_returns(df)

    rolling_return_col = f"rolling_return_{lookback_window}"

    if rolling_return_col not in df.columns:
        df = add_rolling_return(df, lookback_window)

    df["signal"] = np.where(df[rolling_return_col] > 0, 1, 0)
    df["position"] = df["signal"].shift(1).fillna(0)

    return df


def generate_volatility_filter_signal(
    data: pd.DataFrame,
    sma_window: int = 200,
    volatility_window: int = 20,
    volatility_threshold: float = 0.25,
) -> pd.DataFrame:
    """
    Generate volatility-filtered trend signal.

    Signal:
    - 1 when price > SMA_window and rolling volatility < threshold
    - 0 otherwise
    """
    df = data.copy()

    if "daily_return" not in df.columns:
        df = add_returns(df)

    sma_col = f"SMA_{sma_window}"
    vol_col = f"rolling_volatility_{volatility_window}"

    if sma_col not in df.columns:
        df = add_sma(df, sma_window)

    if vol_col not in df.columns:
        df = add_rolling_volatility(df, volatility_window)

    df["signal"] = np.where(
        (df["price"] > df[sma_col]) & (df[vol_col] < volatility_threshold),
        1,
        0,
    )

    df["position"] = df["signal"].shift(1).fillna(0)

    return df


def generate_signal_by_strategy(
    data: pd.DataFrame,
    strategy_type: str,
    parameters: dict,
) -> pd.DataFrame:
    """
    Strategy registry.

    This function routes strategy_type to the correct signal generator.
    """
    if strategy_type == "ma_crossover":
        return generate_ma_crossover_signal(
            data=data,
            short_window=parameters["short_window"],
            long_window=parameters["long_window"],
        )

    if strategy_type == "price_above_sma":
        return generate_price_above_sma_signal(
            data=data,
            window=parameters["window"],
        )

    if strategy_type == "rsi_mean_reversion":
        return generate_rsi_mean_reversion_signal(
            data=data,
            rsi_window=parameters.get("rsi_window", 14),
            oversold_threshold=parameters.get("oversold_threshold", 30),
            exit_threshold=parameters.get("exit_threshold", 50),
        )

    if strategy_type == "momentum":
        return generate_momentum_signal(
            data=data,
            lookback_window=parameters.get("lookback_window", 120),
        )

    if strategy_type == "volatility_filter":
        return generate_volatility_filter_signal(
            data=data,
            sma_window=parameters.get("sma_window", 200),
            volatility_window=parameters.get("volatility_window", 20),
            volatility_threshold=parameters.get("volatility_threshold", 0.25),
        )

    raise ValueError(f"Unknown strategy_type: {strategy_type}")