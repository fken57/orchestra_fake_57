import unittest

from orders.core_threshold import shipping_gap


class TestShippingGap(unittest.TestCase):
    def test_subtotal_below_threshold(self):
        self.assertEqual(shipping_gap(1500), 1500)

    def test_boundary_subtotals(self):
        for subtotal, expected in ((0, 3000), (2999, 1), (3000, 0), (3001, 0)):
            with self.subTest(subtotal=subtotal):
                self.assertEqual(shipping_gap(subtotal), expected)

    def test_negative_subtotal_raises_value_error(self):
        with self.assertRaises(ValueError):
            shipping_gap(-1)

    def test_invalid_types_raise_type_error(self):
        for subtotal in (False, True, 3000.0, "3000", None):
            with self.subTest(subtotal=subtotal):
                with self.assertRaises(TypeError):
                    shipping_gap(subtotal)
