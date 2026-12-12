import unittest

from orders.core_discount import discounted_total


class DiscountedTotalTests(unittest.TestCase):
    def test_rounds_discount_down_to_whole_yen(self):
        self.assertEqual(discounted_total(101, 1, 10), 91)

    def test_applies_discount_to_line_subtotal(self):
        self.assertEqual(discounted_total(101, 3, 25), 228)

    def test_accepts_boundary_percentages(self):
        for percent, expected in ((0, 101), (100, 0)):
            with self.subTest(percent=percent):
                self.assertEqual(discounted_total(101, 1, percent), expected)

    def test_rejects_out_of_range_percentages(self):
        for percent in (-1, 101):
            with self.subTest(percent=percent):
                with self.assertRaises(ValueError):
                    discounted_total(101, 1, percent)

    def test_rejects_boolean_and_non_integer_percentages(self):
        for percent in (False, True, 10.0, "10"):
            with self.subTest(percent=percent):
                with self.assertRaises(TypeError):
                    discounted_total(101, 1, percent)

    def test_propagates_subtotal_type_errors(self):
        for unit_price, quantity in ((True, 1), (101.0, 1), (101, False), (101, 1.0)):
            with self.subTest(unit_price=unit_price, quantity=quantity):
                with self.assertRaises(TypeError):
                    discounted_total(unit_price, quantity, 10)

    def test_propagates_subtotal_range_errors(self):
        for unit_price, quantity in ((-1, 1), (101, -1)):
            with self.subTest(unit_price=unit_price, quantity=quantity):
                with self.assertRaises(ValueError):
                    discounted_total(unit_price, quantity, 10)
