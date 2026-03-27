"""Реестр отчётов — хранит доступные отчёты и находит нужный по имени."""

from src.reports.base import BaseReport


class UnknownReportError(Exception):
    """Запрошенный отчёт не найден в реестре."""


_registry: dict[str, BaseReport] = {}


def register(name: str, report: BaseReport) -> None:
    """Зарегистрировать отчёт под указанным именем."""
    _registry[name] = report


def get_report(name: str) -> BaseReport:
    """Найти отчёт по имени. Бросает UnknownReportError, если отчёт неизвестен."""
    if name not in _registry:
        available = ", ".join(sorted(_registry)) or "(none)"
        raise UnknownReportError(
            f"Unknown report: '{name}'. Available: {available}"
        )
    return _registry[name]


def available_reports() -> list[str]:
    """Вернуть отсортированный список имён доступных отчётов."""
    return sorted(_registry)
