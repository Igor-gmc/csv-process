"""Вывод результата отчёта в консоль."""

from tabulate import tabulate

from src.models import ReportResult


def print_table(result: ReportResult) -> None:
    """Напечатать результат отчёта в виде таблицы."""
    print(tabulate(result.rows, headers=result.headers, tablefmt="grid"))
