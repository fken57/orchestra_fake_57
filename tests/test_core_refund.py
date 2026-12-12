import unittest

from orders.core_refund import retained_total


class RetainedTotalTests(unittest.TestCase):
    def test_retained_total(self) -> None:
        cases = (
            (230, 5, 2, 690),
            (230, 5, 5, 0),
            (230, 5, 0, 1150),
            (0, 5, 2, 0),
            (230, 1, 0, 230),
            (230, 99, 98, 230),
        )
        for unit_price, bought, returned, expected in cases:
            with self.subTest(unit_price=unit_price, bought=bought, returned=returned):
                self.assertEqual(retained_total(unit_price, bought, returned), expected)

    def test_values_outside_allowed_ranges(self) -> None:
        cases = (
            (-1, 5, 2),
            (230, -1, 0),
            (230, 0, 0),
            (230, 100, 0),
            (230, 5, -1),
            (230, 5, 6),
        )
        for unit_price, bought, returned in cases:
            with self.subTest(unit_price=unit_price, bought=bought, returned=returned):
                with self.assertRaises(ValueError):
                    retained_total(unit_price, bought, returned)

    def test_non_integer_arguments(self) -> None:
        for invalid in (True, 1.0, "1", None):
            cases = (
                (invalid, 5, 2),
                (230, invalid, 0),
                (230, 5, invalid),
            )
            for unit_price, bought, returned in cases:
                with self.subTest(unit_price=unit_price, bought=bought, returned=returned):
                    with self.assertRaises(TypeError):
                        retained_total(unit_price, bought, returned)
