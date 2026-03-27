import pytest


CSV_HEADER = "student,date,coffee_spent,sleep_hours,study_hours,mood,exam"

CSV_ROWS = [
    "Alice,2024-06-01,300,5.0,10,ok,Math",
    "Alice,2024-06-02,400,4.0,12,tired,Math",
    "Alice,2024-06-03,500,3.0,14,zombie,Math",
    "Bob,2024-06-01,100,8.0,3,great,Math",
    "Bob,2024-06-02,200,7.0,5,ok,Math",
    "Bob,2024-06-03,150,7.5,4,ok,Math",
]


@pytest.fixture
def csv_file(tmp_path):
    def _make(rows=CSV_ROWS, name="data.csv"):
        content = CSV_HEADER + "\n" + "\n".join(rows) + "\n"
        path = tmp_path / name
        path.write_text(content, encoding="utf-8")
        return str(path)
    return _make


@pytest.fixture
def sample_records():
    return [
        {"student": "Alice", "date": "2024-06-01", "coffee_spent": 300,
         "sleep_hours": 5.0, "study_hours": 10.0, "mood": "ok", "exam": "Math"},
        {"student": "Alice", "date": "2024-06-02", "coffee_spent": 400,
         "sleep_hours": 4.0, "study_hours": 12.0, "mood": "tired", "exam": "Math"},
        {"student": "Alice", "date": "2024-06-03", "coffee_spent": 500,
         "sleep_hours": 3.0, "study_hours": 14.0, "mood": "zombie", "exam": "Math"},
        {"student": "Bob", "date": "2024-06-01", "coffee_spent": 100,
         "sleep_hours": 8.0, "study_hours": 3.0, "mood": "great", "exam": "Math"},
        {"student": "Bob", "date": "2024-06-02", "coffee_spent": 200,
         "sleep_hours": 7.0, "study_hours": 5.0, "mood": "ok", "exam": "Math"},
        {"student": "Bob", "date": "2024-06-03", "coffee_spent": 150,
         "sleep_hours": 7.5, "study_hours": 4.0, "mood": "ok", "exam": "Math"},
    ]
