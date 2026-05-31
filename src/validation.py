"""
validation.py

Validation and period management utilities.

This module handles:
- train/test split
- multi-period split
- warm-up date calculation
- filtering performance period
"""

from datetime import datetime

import pandas as pd
from dateutil.relativedelta import relativedelta


def create_train_test_periods(
    train_start: str,
    train_end: str,
    test_start: str,
    test_end: str,
) -> list[dict]:
    """
    Create train/test period definitions.
    """
    return [
        {
            "period_name": "train",
            "start_date": train_start,
            "end_date": train_end,
        },
        {
            "period_name": "test",
            "start_date": test_start,
            "end_date": test_end,
        },
    ]


def create_multi_periods(
    start_year: int,
    end_year: int,
    step_years: int = 2,
) -> list[dict]:
    """
    Create non-overlapping multi-period definitions.
    """
    periods = []
    current_year = start_year

    while current_year < end_year:
        next_year = min(current_year + step_years, end_year)

        periods.append(
            {
                "period_name": f"{current_year}_{next_year}",
                "start_date": f"{current_year}-01-01",
                "end_date": f"{next_year}-01-01",
            }
        )

        current_year = next_year

    return periods


def subtract_months_from_date(date_str: str, months: int) -> str:
    """
    Subtract months from date string.
    """
    date_obj = datetime.strptime(date_str, "%Y-%m-%d")
    new_date = date_obj - relativedelta(months=months)

    return new_date.strftime("%Y-%m-%d")


def get_warmup_start_date(
    performance_start_date: str,
    warmup_months: int = 12,
) -> str:
    """
    Get warm-up start date.
    """
    return subtract_months_from_date(
        date_str=performance_start_date,
        months=warmup_months,
    )


def filter_performance_period(
    data: pd.DataFrame,
    start_date: str,
    end_date: str,
) -> pd.DataFrame:
    """
    Filter data to official performance period.
    """
    df = data.copy()

    if not isinstance(df.index, pd.DatetimeIndex):
        df.index = pd.to_datetime(df.index)

    return df.loc[(df.index >= start_date) & (df.index < end_date)].copy()


def add_warmup_to_periods(
    periods: list[dict],
    warmup_months: int = 12,
) -> list[dict]:
    """
    Add warm-up start dates to periods.
    """
    updated_periods = []

    for period in periods:
        performance_start_date = period["start_date"]

        data_start_date = get_warmup_start_date(
            performance_start_date=performance_start_date,
            warmup_months=warmup_months,
        )

        updated_period = {
            **period,
            "data_start_date": data_start_date,
            "performance_start_date": performance_start_date,
        }

        updated_periods.append(updated_period)

    return updated_periods