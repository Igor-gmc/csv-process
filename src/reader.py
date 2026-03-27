"""Чтение CSV-файлов и преобразование строк в записи."""

import csv
import os

from src.models import Record


class FileNotFoundError_(Exception):
    """Файл или CSV-файлы в папке не найдены."""


def read_csv(path: str) -> list[Record]:
    """Прочитать один CSV-файл и вернуть список записей."""
    try:
        with open(path, encoding="utf-8") as f:
            reader = csv.DictReader(f)
            return [_convert(row) for row in reader]
    except FileNotFoundError:
        raise FileNotFoundError_(f"File not found: {path}")


def resolve_paths(paths: list[str]) -> list[str]:
    """Развернуть пути: если путь — папка, заменить на все .csv файлы внутри."""
    resolved: list[str] = []
    for path in paths:
        if os.path.isdir(path):
            csv_files = sorted(
                os.path.join(path, f)
                for f in os.listdir(path)
                if f.endswith(".csv")
            )
            if not csv_files:
                raise FileNotFoundError_(f"No .csv files found in directory: {path}")
            resolved.extend(csv_files)
        else:
            resolved.append(path)
    return resolved


def read_csvs(paths: list[str]) -> list[Record]:
    """Прочитать записи из нескольких файлов или папок и объединить в один список."""
    resolved = resolve_paths(paths)
    records: list[Record] = []
    for path in resolved:
        records.extend(read_csv(path))
    return records


def _convert(row: dict[str, str]) -> Record:
    """Преобразовать сырую строку CSV в типизированную запись."""
    return {
        "student": row["student"],
        "date": row["date"],
        "coffee_spent": int(row["coffee_spent"]),
        "sleep_hours": float(row["sleep_hours"]),
        "study_hours": float(row["study_hours"]),
        "mood": row["mood"],
        "exam": row["exam"],
    }
