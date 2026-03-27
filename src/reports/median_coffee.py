"""Отчёт median-coffee — медиана трат на кофе по каждому студенту."""

from collections import defaultdict
from statistics import median

from src.models import Record, ReportResult
from src.reports.base import BaseReport


class MedianCoffeeReport(BaseReport):
    """Считает медиану трат на кофе по каждому студенту, сортирует по убыванию."""

    def build(self, records: list[Record]) -> ReportResult:
        """Построить отчёт: сгруппировать по студенту, посчитать медиану coffee_spent."""
        spending: dict[str, list[int]] = defaultdict(list)
        for record in records:
            spending[record["student"]].append(record["coffee_spent"])

        rows = [
            [student, median(values)]
            for student, values in spending.items()
        ]
        rows.sort(key=lambda row: row[1], reverse=True)

        return ReportResult(
            headers=["student", "median_coffee_spent"],
            rows=rows,
        )
