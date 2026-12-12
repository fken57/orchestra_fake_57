import unittest

from orders.core_subtotal import subtotal


class SubtotalTests(unittest.TestCase):
    def test_returns_subtotal(self) -> None:
        for unit_price, quantity, expected in (
            (250, 3, 750),
            (0, 2, 0),
            (250, 1, 250),
            (250, 99, 24_750),
        ):
            with self.subTest(unit_price=unit_price, quantity=quantity):
                self.assertEqual(subtotal(unit_price, quantity), expected)

    def test_large_unit_price_preserves_precision(self) -> None:
        self.assertEqual(subtotal(10**100 + 1, 99), 99 * 10**100 + 99)

    def test_rejects_out_of_range_arguments(self) -> None:
        for unit_price, quantity in ((-1, 1), (250, 0), (250, 100)):
            with self.subTest(unit_price=unit_price, quantity=quantity):
                with self.assertRaises(ValueError):
                    subtotal(unit_price, quantity)

    def test_rejects_invalid_argument_types(self) -> None:
        for value in (True, False, 1.0, "1", None):
            with self.subTest(argument="unit_price", value=value):
                with self.assertRaises(TypeError):
                    subtotal(value, 1)
            with self.subTest(argument="quantity", value=value):
                with self.assertRaises(TypeError):
                    subtotal(250, value)
