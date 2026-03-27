"""Базовый контракт отчёта."""

from abc import ABC, abstractmethod

from src.models import Record, ReportResult


class BaseReport(ABC):
    """
    Базовый класс для всех отчётов. Определяет контракт: записи на вход, результат на выход.
    Если кто-то попытается создать экземпляр BaseReport напрямую 
    или наследника без реализации build — Python выбросит TypeError
    """

    @abstractmethod
    def build(self, records: list[Record]) -> ReportResult:
        """Построить отчёт по списку записей."""
        ...
