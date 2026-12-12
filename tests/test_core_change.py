import unittest

from orders.core_change import change_due


class ChangeDueTests(unittest.TestCase):
    def test_returns_change_for_overpayment(self) -> None:
        self.assertEqual(change_due(780, 1000), 220)

    def test_returns_zero_for_exact_payment(self) -> None:
        self.assertEqual(change_due(780, 780), 0)

    def test_accepts_zero_amounts(self) -> None:
        self.assertEqual(change_due(0, 0), 0)
        self.assertEqual(change_due(0, 1000), 1000)

    def test_rejects_insufficient_payment(self) -> None:
        with self.assertRaises(ValueError):
            change_due(780, 779)

    def test_rejects_negative_amounts(self) -> None:
        with self.assertRaises(ValueError):
            change_due(-1, 1000)
        with self.assertRaises(ValueError):
            change_due(0, -1)

    def test_rejects_non_integer_totals(self) -> None:
        for total in (True, False, 780.0, "780", None):
            with self.subTest(total=total):
                with self.assertRaises(TypeError):
                    change_due(total, 1000)

    def test_rejects_non_integer_tendered_amounts(self) -> None:
        for tendered in (True, False, 1000.0, "1000", None):
            with self.subTest(tendered=tendered):
                with self.assertRaises(TypeError):
                    change_due(780, tendered)
