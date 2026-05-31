"""
indicators.py

Technical indicators and feature engineering functions.

This module should calculate features only.
It should not generate trading decisions directly.
"""

import numpy as np
import pandas as pd


def get_price_column(data: pd.DataFrame) -> str:
    """
    Select preferred price column.

    Priority:
    1. price
    2. Adj Close
    3. Close
    """
    if "price" in data.columns:
        return "price"

    if "Adj Close" in data.columns:
        return "Adj Close"

    if "Close" in data.columns:
        return "Close"

    raise ValueError("No valid price column found. Expected 'price', 'Adj Close', or 'Close'.")


def add_price_column(data: pd.DataFrame) -> pd.DataFrame:
    """
    Add standard price column.
    """
    df = data.copy()

    price_col = get_price_column(df)
    df["price"] = df[price_col]

    return df


def add_returns(data: pd.DataFrame) -> pd.DataFrame:
    """
    Add daily return and log return.
    """
    df = add_price_column(data)

    df["daily_return"] = df["price"].pct_change()
    df["log_return"] = np.log(df["price"] / df["price"].shift(1))

    return df


def add_sma(data: pd.DataFrame, window: int) -> pd.DataFrame:
    """
    Add simple moving average.
    """
    df = add_price_column(data)

    df[f"SMA_{window}"] = df["price"].rolling(window=window).mean()

    return df


def add_ema(data: pd.DataFrame, window: int) -> pd.DataFrame:
    """
    Add exponential moving average.
    """
    df = add_price_column(data)

    df[f"EMA_{window}"] = df["price"].ewm(span=window, adjust=False).mean()

    return df


def add_rolling_return(data: pd.DataFrame, window: int) -> pd.DataFrame:
    """
    Add rolling return over a fixed window.
    """
    df = add_price_column(data)

    df[f"rolling_return_{window}"] = df["price"] / df["price"].shift(window) - 1

    return df


def add_rolling_volatility(
    data: pd.DataFrame,
    window: int,
    trading_days_per_year: int = 252,
) -> pd.DataFrame:
    """
    Add annualized rolling volatility based on daily returns.
    """
    df = add_returns(data)

    df[f"rolling_volatility_{window}"] = (
        df["daily_return"].rolling(window=window).std() * np.sqrt(trading_days_per_year)
    )

    return df


def add_rsi(data: pd.DataFrame, window: int = 14) -> pd.DataFrame:
    """
    Add Relative Strength Index.
    """
    df = add_price_column(data)

    price_diff = df["price"].diff()

    gain = price_diff.clip(lower=0)
    loss = -price_diff.clip(upper=0)

    avg_gain = gain.rolling(window=window).mean()
    avg_loss = loss.rolling(window=window).mean()

    rs = avg_gain / avg_loss

    df[f"RSI_{window}"] = 100 - (100 / (1 + rs))

    return df


def add_bollinger_bands(
    data: pd.DataFrame,
    window: int = 20,
    num_std: float = 2.0,
) -> pd.DataFrame:
    """
    Add Bollinger Bands.
    """
    df = add_price_column(data)

    middle = df["price"].rolling(window=window).mean()
    rolling_std = df["price"].rolling(window=window).std()

    df[f"BB_middle_{window}"] = middle
    df[f"BB_upper_{window}"] = middle + num_std * rolling_std
    df[f"BB_lower_{window}"] = middle - num_std * rolling_std
    df[f"BB_width_{window}"] = (
        df[f"BB_upper_{window}"] - df[f"BB_lower_{window}"]
    ) / df[f"BB_middle_{window}"]

    return df


def add_drawdown(data: pd.DataFrame) -> pd.DataFrame:
    """
    Add price drawdown.
    """
    df = add_price_column(data)

    df["running_max_price"] = df["price"].cummax()
    df["price_drawdown"] = df["price"] / df["running_max_price"] - 1

    return df


def add_basic_indicators(
    data: pd.DataFrame,
    short_window: int,
    long_window: int,
) -> pd.DataFrame:
    """
    Backward-compatible indicator function for MA crossover.

    Adds:
    - price
    - daily_return
    - SMA_short
    - SMA_long
    """
    df = add_returns(data)
    df = add_sma(df, short_window)
    df = add_sma(df, long_window)

    return df


def add_all_basic_indicators(
    data: pd.DataFrame,
    sma_windows: list[int] | None = None,
    ema_windows: list[int] | None = None,
    rsi_windows: list[int] | None = None,
    volatility_windows: list[int] | None = None,
    rolling_return_windows: list[int] | None = None,
    bollinger_window: int = 20,
    bollinger_num_std: float = 2.0,
) -> pd.DataFrame:
    """
    Add a standard set of indicators.
    """
    if sma_windows is None:
        sma_windows = [20, 50, 100, 200]

    if ema_windows is None:
        ema_windows = [20, 50]

    if rsi_windows is None:
        rsi_windows = [14]

    if volatility_windows is None:
        volatility_windows = [20, 60]

    if rolling_return_windows is None:
        rolling_return_windows = [20, 60, 120]

    df = data.copy()

    df = add_returns(df)

    for window in sma_windows:
        df = add_sma(df, window)

    for window in ema_windows:
        df = add_ema(df, window)

    for window in volatility_windows:
        df = add_rolling_volatility(df, window)

    for window in rolling_return_windows:
        df = add_rolling_return(df, window)

    for window in rsi_windows:
        df = add_rsi(df, window)

    df = add_bollinger_bands(
        df,
        window=bollinger_window,
        num_std=bollinger_num_std,
    )

    df = add_drawdown(df)

    return df