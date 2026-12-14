import csv
import io
import os
import tempfile
import unittest

from database import Database


class DatabaseCsvExportTest(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.database = Database(os.path.join(self.temp_dir.name, "expenses.db"))

    def tearDown(self):
        self.database.conn.close()
        self.temp_dir.cleanup()

    def test_export_quotes_commas_quotes_and_newlines(self):
        self.database.add_expense(
            7,
            12.5,
            'Food, "cafe"',
            tags="lunch,near campus",
            note="first line\nsecond line",
        )

        rows = list(csv.reader(io.StringIO(self.database.export_csv(7))))

        self.assertEqual(rows[0], ["id", "amount", "category", "date", "tags", "note"])
        self.assertEqual(rows[1][2], 'Food, "cafe"')
        self.assertEqual(rows[1][4], "lunch,near campus")
        self.assertEqual(rows[1][5], "first line\nsecond line")

    def test_export_neutralizes_spreadsheet_formula_text(self):
        self.database.add_expense(
            7,
            12.5,
            "=1+1",
            tags="  @SUM(A1:A2)",
            note="-2+3",
        )

        row = list(csv.reader(io.StringIO(self.database.export_csv(7))))[1]

        self.assertEqual(row[2], "'=1+1")
        self.assertEqual(row[4], "'  @SUM(A1:A2)")
        self.assertEqual(row[5], "'-2+3")


if __name__ == "__main__":
    unittest.main()
