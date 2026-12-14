import unittest

from utils import parse_expense


class ExpenseParserTest(unittest.TestCase):
    def test_rejects_zero_and_overflowing_expense_amounts(self):
        self.assertIsNone(parse_expense("spent 0 on lunch"))
        self.assertIsNone(parse_expense("Lunch 0.00"))
        self.assertIsNone(parse_expense(f"{'9' * 400} lunch"))

    def test_keeps_valid_positive_expense_amounts(self):
        self.assertEqual(parse_expense("spent 125.50 on lunch"), (125.5, "Lunch"))


if __name__ == "__main__":
    unittest.main()
