import pytest

from src.reports.registry import (
    register,
    get_report,
    available_reports,
    UnknownReportError,
    _registry,
)
from src.reports.base import BaseReport
from src.models import Record, ReportResult


class FakeReport(BaseReport):
    def build(self, records: list[Record]) -> ReportResult:
        return ReportResult(headers=[], rows=[])


class TestRegistry:
    def setup_method(self):
        self._backup = dict(_registry)
        _registry.clear()

    def teardown_method(self):
        _registry.clear()
        _registry.update(self._backup)

    def test_register_and_get(self):
        report = FakeReport()
        register("test-report", report)

        assert get_report("test-report") is report

    def test_unknown_report_raises(self):
        with pytest.raises(UnknownReportError, match="Unknown report"):
            get_report("nonexistent")

    def test_available_reports(self):
        register("beta", FakeReport())
        register("alpha", FakeReport())

        assert available_reports() == ["alpha", "beta"]
