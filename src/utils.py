"""
utils.py

General utility functions used across the quant research platform.
"""

from pathlib import Path
from typing import Union


def ensure_directory_exists(path: Union[str, Path]) -> None:
    """
    Ensure that a directory exists.
    """
    Path(path).mkdir(parents=True, exist_ok=True)


def ensure_parent_directory_exists(file_path: Union[str, Path]) -> None:
    """
    Ensure that the parent directory of a file path exists.
    """
    Path(file_path).parent.mkdir(parents=True, exist_ok=True)


def safe_ticker_name(ticker: str) -> str:
    """
    Convert ticker into a file-safe name.

    Examples
    --------
    VFV.TO -> VFV_TO
    BRK-B -> BRK_B
    """
    return (
        ticker.replace(".", "_")
        .replace("-", "_")
        .replace("/", "_")
        .replace(" ", "_")
    )


def safe_strategy_name(strategy_type: str) -> str:
    """
    Convert strategy type into a file-safe name.
    """
    return (
        strategy_type.replace(".", "_")
        .replace("-", "_")
        .replace("/", "_")
        .replace(" ", "_")
    )


def format_percent(value: float, decimals: int = 2) -> str:
    """
    Format decimal value as percentage.
    """
    return f"{value:.{decimals}%}"


def format_number(value: float, decimals: int = 2) -> str:
    """
    Format number with fixed decimals.
    """
    return f"{value:.{decimals}f}"


def validate_positive_integer(value: int, name: str) -> None:
    """
    Validate positive integer.
    """
    if not isinstance(value, int):
        raise TypeError(f"{name} must be an integer.")

    if value <= 0:
        raise ValueError(f"{name} must be positive.")


def validate_window_pair(short_window: int, long_window: int) -> None:
    """
    Validate moving average window pair.
    """
    validate_positive_integer(short_window, "short_window")
    validate_positive_integer(long_window, "long_window")

    if short_window >= long_window:
        raise ValueError("short_window must be smaller than long_window.")