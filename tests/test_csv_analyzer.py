import unittest
import tempfile
import os
from tools.csv_analyzer import CSVAnalyzer


class TestCSVAnalyzer(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.NamedTemporaryFile(
            mode="w", suffix=".csv", delete=False
        )
        self.temp.write("name,age\nAlice,25\nBob,30\n")
        self.temp.close()

    def tearDown(self):
        os.unlink(self.temp.name)

    def test_row_count(self):
        analyzer = CSVAnalyzer(self.temp.name)
        self.assertEqual(analyzer.row_count(), 2)

    def test_column_names(self):
        analyzer = CSVAnalyzer(self.temp.name)
        self.assertEqual(analyzer.column_names(), ["name", "age"])

    def test_empty_file(self):
        with open(self.temp.name, "w") as f:
            f.write("name,age\n")
        analyzer = CSVAnalyzer(self.temp.name)
        self.assertEqual(analyzer.row_count(), 0)

    def test_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            CSVAnalyzer("nonexistent_file.csv")

    def test_column_count(self):
        analyzer = CSVAnalyzer(self.temp.name)
        self.assertEqual(analyzer.column_count(), 2)


if __name__ == "__main__":
    unittest.main()
