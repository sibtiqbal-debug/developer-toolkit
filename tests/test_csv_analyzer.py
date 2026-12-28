
import unittest
import tempfile
from pathlib import Path

from tools.csv_analyzer import analyze_csv


class TestCSVAnalyzer(unittest.TestCase):

    def create_csv(self, content):
        temp = tempfile.NamedTemporaryFile(
            mode="w",
            suffix=".csv",
            encoding="utf-8",
            delete=False
        )
        temp.write(content)
        temp.close()
        self.addCleanup(Path(temp.name).unlink, missing_ok=True)
        return temp.name

    def test_row_and_column_count(self):
        path = self.create_csv(
            "name,age\nAlice,22\nBob,25\n"
        )
        result = analyze_csv(path)

        self.assertEqual(result["rows"], 2)
        self.assertEqual(result["columns"], 2)

    def test_column_names(self):
        path = self.create_csv(
            "name,age\nAlice,22\n"
        )
        result = analyze_csv(path)

        self.assertEqual(
            result["column_names"], ["name", "age"]
        )

    def test_missing_values(self):
        path = self.create_csv(
            "name,age\nAlice,22\nBob,\n"
        )
        result = analyze_csv(path)

        self.assertEqual(result["missing_values"]["age"], 1)

    def test_duplicate_rows(self):
        path = self.create_csv(
            "name,age\nAlice,22\nAlice,22\nBob,25\n"
        )
        result = analyze_csv(path)

        self.assertEqual(result["duplicate_rows"], 1)

    def test_numeric_statistics(self):
        path = self.create_csv(
            "name,score\nAlice,10\nBob,20\n"
        )
        result = analyze_csv(path)

        stats = result["numeric_statistics"]["score"]

        self.assertEqual(stats["minimum"], 10)
        self.assertEqual(stats["maximum"], 20)
        self.assertEqual(stats["average"], 15)

    def test_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            analyze_csv("nonexistent_file.csv")

    def test_invalid_extension(self):
        with tempfile.NamedTemporaryFile(
            suffix=".txt"
        ) as temp:
            with self.assertRaises(ValueError):
                analyze_csv(temp.name)


if __name__ == "__main__":
    unittest.main()
