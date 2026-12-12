import unittest
from unittest.mock import patch

from orders.view_line_total import line_total_label


class TestLineTotalLabel(unittest.TestCase):
    def test_formats_subtotal(self):
        self.assertEqual(line_total_label(350, 3), "1,050円")

    def test_formats_zero_subtotal(self):
        self.assertEqual(line_total_label(0, 99), "0円")

    def test_accepts_quantity_boundaries(self):
        for quantity, expected in ((1, "350円"), (99, "34,650円")):
            with self.subTest(quantity=quantity):
                self.assertEqual(line_total_label(350, quantity), expected)

    def test_rejects_out_of_range_values(self):
        for unit_price, quantity in ((350, 0), (350, 100), (-1, 3)):
            with self.subTest(unit_price=unit_price, quantity=quantity):
                with self.assertRaises(ValueError):
                    line_total_label(unit_price, quantity)

    def test_rejects_invalid_types_for_each_argument(self):
        for value in (True, False, 3.0, "3", None):
            with self.subTest(argument="unit_price", value=value):
                with self.assertRaises(TypeError):
                    line_total_label(value, 3)
            with self.subTest(argument="quantity", value=value):
                with self.assertRaises(TypeError):
                    line_total_label(350, value)

    def test_propagates_subtotal_error(self):
        error = ValueError("小計を計算できません")
        with patch("orders.view_line_total.subtotal", side_effect=error):
            with self.assertRaises(ValueError) as raised:
                line_total_label(350, 3)
        self.assertIs(raised.exception, error)

    def test_propagates_format_yen_error(self):
        error = ValueError("円表記に整形できません")
        with patch("orders.view_line_total.format_yen", side_effect=error):
            with self.assertRaises(ValueError) as raised:
                line_total_label(350, 3)
        self.assertIs(raised.exception, error)
