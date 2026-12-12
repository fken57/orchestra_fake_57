import unittest

from orders.handler_backorder import allocate_stock


class AllocateStockTests(unittest.TestCase):
    def test_allocation_for_available_stock(self):
        for stock, expected in (
            (0, (0, 3)),
            (2, (2, 1)),
            (3, (3, 0)),
            (5, (3, 0)),
        ):
            with self.subTest(stock=stock):
                self.assertEqual(allocate_stock(stock, 3), expected)

    def test_accepts_minimum_and_maximum_order_quantities(self):
        self.assertEqual(allocate_stock(1, 1), (1, 0))
        self.assertEqual(allocate_stock(100, 99), (99, 0))

    def test_rejects_negative_stock(self):
        with self.assertRaises(ValueError):
            allocate_stock(-1, 3)

    def test_rejects_out_of_range_order_quantities(self):
        for quantity in (0, 100):
            with self.subTest(quantity=quantity):
                with self.assertRaises(ValueError):
                    allocate_stock(5, quantity)

    def test_rejects_non_integer_stock(self):
        for stock in (False, 2.0, "2", None):
            with self.subTest(stock=stock):
                with self.assertRaises(TypeError):
                    allocate_stock(stock, 3)

    def test_rejects_non_integer_order_quantities_when_stock_is_zero(self):
        for quantity in (True, 3.0, "3", None):
            with self.subTest(quantity=quantity):
                with self.assertRaises(TypeError):
                    allocate_stock(0, quantity)
