
import unittest
import tempfile
import os

from tools.csv_analyzer import analyze_csv


class TestCSVAnalyzer(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.NamedTemporaryFile(
            mode="w",
            suffix=".csv",
            encoding="utf-8",
            delete=False
        )
        self.temp.close()

    def tearDown(self):
        if os.path.exists(self.temp.name):
            os.unlink(self.temp.name)

    def write_csv(self, content):
        with open(self.temp.name, "w", encoding="utf-8") as file:
            file.write(content)

    def test_row_and_column_count(self):
        self.write_csv("name,age\nAlice,25\nBob,30\n")
        result = analyze_csv(self.temp.name)

        self.assertEqual(result["rows"], 2)
        self.assertEqual(result["columns"], 2)

    def test_column_names(self):
        self.write_csv("name,age\nAlice,25\n")
        result = analyze_csv(self.temp.name)

        self.assertEqual(result["column_names"], ["name", "age"])

    def test_missing_values(self):
        self.write_csv("name,age\nAlice,25\nBob,\n")
        result = analyze_csv(self.temp.name)

        self.assertEqual(result["missing_values"]["age"], 1)

    def test_duplicate_rows(self):
        self.write_csv(
            "name,age\nAlice,25\nBob,30\nAlice,25\n"
        )
        result = analyze_csv(self.temp.name)

        self.assertEqual(result["duplicate_rows"], 1)

    def test_numeric_statistics(self):
        self.write_csv("name,score\nAlice,10\nBob,20\nCharlie,30\n")
        result = analyze_csv(self.temp.name)

        stats = result["numeric_statistics"]["score"]

        self.assertEqual(stats["count"], 3)
        self.assertEqual(stats["minimum"], 10)
        self.assertEqual(stats["maximum"], 30)
        self.assertEqual(stats["average"], 20)

    def test_empty_file(self):
        self.write_csv("")
        with self.assertRaises(ValueError):
            analyze_csv(self.temp.name)

    def test_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            analyze_csv("nonexistent_file.csv")

    def test_invalid_extension(self):
        path = self.temp.name.replace(".csv", ".txt")
        try:
            with open(path, "w") as file:
                file.write("name\nAlice\n")

            with self.assertRaises(ValueError):
                analyze_csv(path)
        finally:
            if os.path.exists(path):
                os.unlink(path)

    def test_extra_columns(self):
        self.write_csv("name,age\nAlice,25,extra\n")

        with self.assertRaises(ValueError):
            analyze_csv(self.temp.name)

    def test_no_numeric_columns(self):
        self.write_csv("name,city\nAlice,Prague\nBob,London\n")
        result = analyze_csv(self.temp.name)

        self.assertEqual(result["numeric_statistics"], {})


if __name__ == "__main__":
    unittest.main()
