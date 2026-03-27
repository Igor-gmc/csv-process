from src.reports.median_coffee import MedianCoffeeReport


class TestMedianCoffeeReport:
    def setup_method(self):
        self.report = MedianCoffeeReport()

    def test_median_per_student(self, sample_records):
        result = self.report.build(sample_records)

        assert result.headers == ["student", "median_coffee_spent"]
        # Alice: median(300, 400, 500) = 400
        # Bob: median(100, 200, 150) = 150
        assert len(result.rows) == 2
        assert result.rows[0] == ["Alice", 400]
        assert result.rows[1] == ["Bob", 150]

    def test_sorted_descending(self, sample_records):
        result = self.report.build(sample_records)

        medians = [row[1] for row in result.rows]
        assert medians == sorted(medians, reverse=True)

    def test_single_record_per_student(self):
        records = [
            {"student": "Eve", "date": "2024-06-01", "coffee_spent": 250,
             "sleep_hours": 6.0, "study_hours": 8.0, "mood": "ok", "exam": "Math"},
        ]
        result = self.report.build(records)

        assert len(result.rows) == 1
        assert result.rows[0] == ["Eve", 250]

    def test_even_number_of_values(self):
        records = [
            {"student": "Eve", "date": "2024-06-01", "coffee_spent": 100,
             "sleep_hours": 6.0, "study_hours": 8.0, "mood": "ok", "exam": "Math"},
            {"student": "Eve", "date": "2024-06-02", "coffee_spent": 200,
             "sleep_hours": 6.0, "study_hours": 8.0, "mood": "ok", "exam": "Math"},
        ]
        result = self.report.build(records)

        # median(100, 200) = 150
        assert result.rows[0] == ["Eve", 150]
