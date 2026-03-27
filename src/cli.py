"""CLI-обвязка: парсинг аргументов, запуск сценария, обработка ошибок."""

import argparse
import sys

from src.reader import read_csvs, FileNotFoundError_
from src.reports.registry import get_report, UnknownReportError
from src.output import print_table


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Разобрать аргументы командной строки."""
    parser = argparse.ArgumentParser(description="Student exam report generator")
    parser.add_argument("--files", nargs="+", required=True, help="CSV file paths")
    parser.add_argument("--report", required=True, help="Report name")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> None:
    """Основной сценарий: получить аргументы, прочитать данные, построить отчёт, вывести."""
    args = parse_args(argv)

    try:
        report = get_report(args.report)
    except UnknownReportError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    try:
        records = read_csvs(args.files)
    except FileNotFoundError_ as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    result = report.build(records)
    print_table(result)
