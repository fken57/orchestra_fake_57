"""返却容器の預り残高のテスト。"""

import unittest

from orders.core_deposit import deposit_balance


class DepositBalanceTests(unittest.TestCase):
    def test_balance(self):
        cases = (
            (5, 2, 300),
            (0, 0, 0),
            (99, 99, 0),
            (99, 0, 9900),
            (2, 2, 0),
            (2, 1, 100),
        )
        for issued, returned, expected in cases:
            with self.subTest(issued=issued, returned=returned):
                self.assertEqual(deposit_balance(issued, returned), expected)

    def test_invalid_counts_raise_value_error(self):
        cases = ((-1, 0), (100, 0), (5, -1), (2, 3), (0, 1))
        for issued, returned in cases:
            with self.subTest(issued=issued, returned=returned):
                with self.assertRaises(ValueError):
                    deposit_balance(issued, returned)

    def test_non_integer_counts_raise_type_error(self):
        for invalid in (False, True, 1.0, "1", None):
            with self.subTest(argument="issued", value=invalid):
                with self.assertRaises(TypeError):
                    deposit_balance(invalid, 0)
            with self.subTest(argument="returned", value=invalid):
                with self.assertRaises(TypeError):
                    deposit_balance(5, invalid)
