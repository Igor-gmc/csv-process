"""Точка входа: регистрация отчётов и запуск CLI."""

from src.reports.median_coffee import MedianCoffeeReport
from src.reports.registry import register
from src.cli import main

register("median-coffee", MedianCoffeeReport())

if __name__ == "__main__":
    main()
