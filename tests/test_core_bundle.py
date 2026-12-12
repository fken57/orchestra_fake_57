import unittest

from orders.core_bundle import bundle_price


class BundlePriceTests(unittest.TestCase):
    def test_prices_for_singles_and_bundles(self):
        for quantity, expected in ((2, 360), (3, 500), (4, 680), (6, 1000)):
            with self.subTest(quantity=quantity):
                self.assertEqual(bundle_price(quantity), expected)

    def test_quantity_bounds(self):
        for quantity, expected in ((0, 0), (999, 166500)):
            with self.subTest(quantity=quantity):
                self.assertEqual(bundle_price(quantity), expected)

    def test_rejects_quantities_outside_bounds(self):
        for quantity in (-1, 1000):
            with self.subTest(quantity=quantity):
                with self.assertRaises(ValueError):
                    bundle_price(quantity)

    def test_rejects_invalid_quantity_types(self):
        for quantity in (False, True, 3.0, "3", None):
            with self.subTest(quantity=quantity):
                with self.assertRaises(TypeError):
                    bundle_price(quantity)
