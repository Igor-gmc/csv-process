"""Сущности предметной области."""

from dataclasses import dataclass, field


Record = dict[str, str | int | float]
"""Одна запись из CSV — состояние студента в конкретную дату."""


@dataclass
class ReportResult:
    """Результат отчёта — заголовки колонок и строки данных."""

    headers: list[str]
    rows: list[list]
