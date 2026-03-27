import pytest

from src.reader import read_csv, read_csvs, resolve_paths, FileNotFoundError_


class TestReadCsv:
    def test_reads_single_file(self, csv_file):
        path = csv_file()
        records = read_csv(path)

        assert len(records) == 6
        assert records[0]["student"] == "Alice"
        assert records[0]["coffee_spent"] == 300
        assert isinstance(records[0]["coffee_spent"], int)
        assert isinstance(records[0]["sleep_hours"], float)

    def test_file_not_found(self):
        with pytest.raises(FileNotFoundError_):
            read_csv("nonexistent.csv")


class TestReadCsvs:
    def test_merges_multiple_files(self, csv_file):
        path1 = csv_file(name="first.csv")
        path2 = csv_file(name="second.csv")
        records = read_csvs([path1, path2])

        assert len(records) == 12

    def test_stops_on_missing_file(self, csv_file):
        path = csv_file()
        with pytest.raises(FileNotFoundError_):
            read_csvs([path, "missing.csv"])

    def test_reads_directory(self, csv_file, tmp_path):
        csv_file(name="a.csv")
        csv_file(name="b.csv")
        records = read_csvs([str(tmp_path)])

        assert len(records) == 12

    def test_empty_directory(self, tmp_path):
        with pytest.raises(FileNotFoundError_, match="No .csv files"):
            read_csvs([str(tmp_path)])


class TestResolvePaths:
    def test_file_path_unchanged(self):
        assert resolve_paths(["some/file.csv"]) == ["some/file.csv"]

    def test_directory_expands_to_csv_files(self, csv_file, tmp_path):
        csv_file(name="z.csv")
        csv_file(name="a.csv")
        result = resolve_paths([str(tmp_path)])

        assert len(result) == 2
        assert result[0].endswith("a.csv")
        assert result[1].endswith("z.csv")
