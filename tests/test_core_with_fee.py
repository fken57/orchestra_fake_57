import unittest

from orders.core_with_fee import single_line_due


class TestSingleLineDue(unittest.TestCase):
    def test_pickup_and_delivery_totals(self):
        self.assertEqual(single_line_due(500, 3, "pickup"), 1500)
        self.assertEqual(single_line_due(500, 3, "delivery"), 1850)

    def test_zero_unit_price_and_minimum_quantity(self):
        self.assertEqual(single_line_due(0, 1, "delivery"), 350)
        self.assertEqual(single_line_due(500, 1, "pickup"), 500)

    def test_maximum_quantity_adds_delivery_fee_once(self):
        self.assertEqual(single_line_due(500, 99, "delivery"), 49850)

    def test_invalid_values_raise_value_error(self):
        cases = (
            (-1, 1, "pickup"),
            (500, 0, "pickup"),
            (500, 100, "pickup"),
            (500, 1, "unknown"),
        )
        for unit_price, quantity, method in cases:
            with self.subTest(unit_price=unit_price, quantity=quantity, method=method):
                with self.assertRaises(ValueError):
                    single_line_due(unit_price, quantity, method)

    def test_invalid_types_raise_type_error(self):
        cases = (
            (False, 1, "pickup"),
            (500.0, 1, "pickup"),
            (500, True, "pickup"),
            (500, "1", "pickup"),
            (500, 1, None),
        )
        for unit_price, quantity, method in cases:
            with self.subTest(unit_price=unit_price, quantity=quantity, method=method):
                with self.assertRaises(TypeError):
                    single_line_due(unit_price, quantity, method)
