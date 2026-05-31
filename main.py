"""
main.py

v1.0 complete framework entry point.

main.py only:
1. Loads experiment config.
2. Starts experiment workflow.
"""

from src.config import EXPERIMENT_CONFIG
from src.experiment import run_multi_strategy_experiments


def main() -> None:
    """
    Start experiment workflow.
    """
    run_multi_strategy_experiments(EXPERIMENT_CONFIG)


if __name__ == "__main__":
    main()