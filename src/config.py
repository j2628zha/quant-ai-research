"""
config.py

v1.1 parameter robustness configuration.

This version supports:
- fixed single-parameter strategy configs
- parameter_grid configs
- automatic robustness testing
"""

# =========================
# General backtest settings
# =========================

TRADING_DAYS_PER_YEAR = 252

TRANSACTION_COST = 0.001  # 0.1% per position change

INITIAL_CAPITAL = 1.0

WARMUP_MONTHS = 12


# =========================
# Platform information
# =========================

PLATFORM_VERSION = "v1.1-parameter-robustness"


# =========================
# Universe / tickers
# =========================

DEFAULT_TICKERS = [
    "SPY",
    "QQQ",
    "VFV.TO",
]


# =========================
# Multi-period validation settings
# =========================

DEFAULT_PERIODS = [
    {
        "period_name": "2015_2017",
        "start_date": "2015-01-01",
        "end_date": "2017-01-01",
    },
    {
        "period_name": "2017_2019",
        "start_date": "2017-01-01",
        "end_date": "2019-01-01",
    },
    {
        "period_name": "2019_2021",
        "start_date": "2019-01-01",
        "end_date": "2021-01-01",
    },
    {
        "period_name": "2021_2023",
        "start_date": "2021-01-01",
        "end_date": "2023-01-01",
    },
    {
        "period_name": "2023_2025",
        "start_date": "2023-01-01",
        "end_date": "2025-01-01",
    },
]


# =========================
# Strategy configurations
# =========================
#
# Important:
# - "parameters" means one fixed parameter set.
# - "parameter_grid" means multiple parameter combinations.
#
# The experiment engine will automatically expand parameter_grid into
# multiple concrete strategy configs.
# =========================

STRATEGY_CONFIGS = [
    # -------------------------
    # Moving Average Crossover
    # -------------------------
    {
        "strategy_name": "Moving Average Crossover",
        "strategy_type": "ma_crossover",
        "strategy_version": "1.1",
        "parameter_grid": {
            "short_window": [10, 20, 50],
            "long_window": [50, 100, 200],
        },
        "parameter_constraints": {
            "short_less_than_long": True,
        },
        "hypothesis": (
            "A moving average crossover may capture trend-following behavior. "
            "Robustness should be tested across multiple short and long windows."
        ),
    },

    # -------------------------
    # Price Above SMA
    # -------------------------
    {
        "strategy_name": "Price Above SMA",
        "strategy_type": "price_above_sma",
        "strategy_version": "1.1",
        "parameter_grid": {
            "window": [50, 100, 150, 200, 252],
        },
        "hypothesis": (
            "When price is above a moving average, the asset may be in a favorable "
            "trend regime. Robustness should be tested across different SMA windows."
        ),
    },

    # -------------------------
    # RSI Mean Reversion
    # -------------------------
    {
        "strategy_name": "RSI Mean Reversion",
        "strategy_type": "rsi_mean_reversion",
        "strategy_version": "1.1",
        "parameter_grid": {
            "rsi_window": [10, 14],
            "oversold_threshold": [25, 30, 35],
            "exit_threshold": [45, 50, 55],
        },
        "parameter_constraints": {
            "oversold_less_than_exit": True,
        },
        "hypothesis": (
            "When RSI is oversold, short-term mean reversion may occur. "
            "Robustness should be tested across RSI windows and threshold levels."
        ),
    },

    # -------------------------
    # Momentum
    # -------------------------
    {
        "strategy_name": "Momentum",
        "strategy_type": "momentum",
        "strategy_version": "1.1",
        "parameter_grid": {
            "lookback_window": [20, 60, 120, 180, 252],
        },
        "hypothesis": (
            "Assets with positive medium-term momentum may continue to perform well. "
            "Robustness should be tested across multiple lookback windows."
        ),
    },

    # -------------------------
    # Volatility Filter
    # -------------------------
    {
        "strategy_name": "Volatility Filter",
        "strategy_type": "volatility_filter",
        "strategy_version": "1.1",
        "parameter_grid": {
            "sma_window": [100, 150, 200],
            "volatility_window": [20, 60],
            "volatility_threshold": [0.20, 0.25, 0.30],
        },
        "hypothesis": (
            "A volatility-filtered trend strategy may reduce drawdowns by holding "
            "the asset only during favorable trend and volatility regimes."
        ),
    },
]


# =========================
# Output directories
# =========================

REPORTS_DIR = "reports"

DATA_RAW_DIR = "data/raw"

DATA_PROCESSED_DIR = "data/processed"

OUTPUT_DIR = "reports/v1_1"


# =========================
# Data cache settings
# =========================

USE_DATA_CACHE = True

FORCE_DOWNLOAD = False


# =========================
# Main experiment config
# =========================

EXPERIMENT_CONFIG = {
    "platform_version": PLATFORM_VERSION,

    "tickers": DEFAULT_TICKERS,
    "periods": DEFAULT_PERIODS,
    "strategy_configs": STRATEGY_CONFIGS,

    "transaction_cost": TRANSACTION_COST,
    "trading_days_per_year": TRADING_DAYS_PER_YEAR,
    "warmup_months": WARMUP_MONTHS,

    "use_cache": USE_DATA_CACHE,
    "cache_dir": DATA_RAW_DIR,
    "force_download": FORCE_DOWNLOAD,

    "output_dir": OUTPUT_DIR,
}