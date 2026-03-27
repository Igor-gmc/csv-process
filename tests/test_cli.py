import pytest

from src.reports.median_coffee import MedianCoffeeReport
from src.reports.registry import register, _registry
from src.cli import main


@pytest.fixture(autouse=True)
def _setup_registry():
    backup = dict(_registry)
    _registry.clear()
    register("median-coffee", MedianCoffeeReport())
    yield
    _registry.clear()
    _registry.update(backup)


class TestCliErrors:
    def test_missing_file(self, capsys):
        with pytest.raises(SystemExit, match="1"):
            main(["--files", "nonexistent.csv", "--report", "median-coffee"])

        assert "File not found" in capsys.readouterr().err

    def test_unknown_report(self, capsys):
        with pytest.raises(SystemExit, match="1"):
            main(["--files", "data/math.csv", "--report", "unknown"])

        assert "Unknown report" in capsys.readouterr().err


class TestCliHappyPath:
    def test_runs_with_real_data(self, csv_file, capsys):
        path = csv_file()
        main(["--files", path, "--report", "median-coffee"])

        output = capsys.readouterr().out
        assert "Alice" in output
        assert "Bob" in output
