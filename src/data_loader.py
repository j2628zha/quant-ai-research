"""
data_loader.py

Data loading utilities for the quant research platform.

This module handles:
- downloading historical price data from yfinance
- saving raw data to local CSV cache
- loading cached data if available
- standardizing price data columns
"""

from pathlib import Path

import pandas as pd
import yfinance as yf

from src.utils import ensure_directory_exists, safe_ticker_name


def standardize_price_data(data: pd.DataFrame) -> pd.DataFrame:
    """
    Standardize downloaded or cached price data.

    This function:
    - flattens yfinance MultiIndex columns if needed
    - ensures the index is DatetimeIndex
    - sorts by date
    - drops fully empty rows
    """
    df = data.copy()

    if isinstance(df.columns, pd.MultiIndex):
        # For single-ticker yfinance data, this usually removes the ticker level.
        df.columns = df.columns.get_level_values(0)

    if not isinstance(df.index, pd.DatetimeIndex):
        df.index = pd.to_datetime(df.index)

    df = df.sort_index()
    df = df.dropna(how="all")

    # Remove duplicate columns if they appear after flattening.
    df = df.loc[:, ~df.columns.duplicated()]

    return df


def build_cache_file_path(
    ticker: str,
    start: str,
    end: str,
    cache_dir: str = "data/raw",
) -> Path:
    """
    Build local cache file path.
    """
    safe_ticker = safe_ticker_name(ticker)
    file_name = f"{safe_ticker}_{start}_{end}.csv"

    return Path(cache_dir) / file_name


def save_price_data_to_cache(
    data: pd.DataFrame,
    cache_file_path: Path,
) -> None:
    """
    Save price data to cache.
    """
    ensure_directory_exists(cache_file_path.parent)
    data.to_csv(cache_file_path)


def load_price_data_from_cache(
    cache_file_path: Path,
) -> pd.DataFrame:
    """
    Load price data from cache.
    """
    data = pd.read_csv(
        cache_file_path,
        index_col=0,
        parse_dates=True,
    )

    return standardize_price_data(data)


def download_price_data_from_yfinance(
    ticker: str,
    start: str,
    end: str,
) -> pd.DataFrame:
    """
    Download historical price data from Yahoo Finance.
    """
    data = yf.download(
        ticker,
        start=start,
        end=end,
        auto_adjust=False,
        progress=True,
    )

    if data.empty:
        raise ValueError(f"No data downloaded for ticker: {ticker}")

    data = standardize_price_data(data)

    return data


def download_price_data(
    ticker: str,
    start: str,
    end: str,
    use_cache: bool = True,
    cache_dir: str = "data/raw",
    force_download: bool = False,
) -> pd.DataFrame:
    """
    Load historical price data with optional local caching.
    """
    cache_file_path = build_cache_file_path(
        ticker=ticker,
        start=start,
        end=end,
        cache_dir=cache_dir,
    )

    if use_cache and cache_file_path.exists() and not force_download:
        print(f"Loading cached data: {cache_file_path}")
        return load_price_data_from_cache(cache_file_path)

    print(f"Downloading data from yfinance: {ticker}, {start} to {end}")

    data = download_price_data_from_yfinance(
        ticker=ticker,
        start=start,
        end=end,
    )

    if use_cache:
        print(f"Saving data to cache: {cache_file_path}")
        save_price_data_to_cache(data, cache_file_path)

    return data