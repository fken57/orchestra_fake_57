import unittest

from orders.view_stock import stock_label


class StockLabelTests(unittest.TestCase):
    def test_labels(self) -> None:
        for remaining, expected in (
            (0, "売切"),
            (1, "残りわずか"),
            (2, "残りわずか"),
            (3, "残りわずか"),
            (4, "販売中"),
            (10**30, "販売中"),
        ):
            with self.subTest(remaining=remaining):
                self.assertEqual(stock_label(remaining), expected)

    def test_rejects_negative_stock(self) -> None:
        with self.assertRaises(ValueError):
            stock_label(-1)

    def test_rejects_bool_and_non_integer_stock(self) -> None:
        for remaining in (False, True, 1.0, "1", None):
            with self.subTest(remaining=remaining):
                with self.assertRaises(TypeError):
                    stock_label(remaining)
