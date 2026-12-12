import unittest

from orders.core_weight import weighed_price


class WeighedPriceTests(unittest.TestCase):
    def test_rounds_down_after_calculating_price_for_total_weight(self):
        self.assertEqual(weighed_price(199, 150), 298)

    def test_returns_zero_when_price_is_less_than_one_yen(self):
        self.assertEqual(weighed_price(99, 1), 0)

    def test_returns_unit_price_for_100_grams(self):
        self.assertEqual(weighed_price(199, 100), 199)

    def test_accepts_zero_for_either_argument(self):
        self.assertEqual(weighed_price(0, 150), 0)
        self.assertEqual(weighed_price(199, 0), 0)
        self.assertEqual(weighed_price(0, 0), 0)

    def test_preserves_precision_for_very_large_unit_price(self):
        self.assertEqual(weighed_price(10**400 + 199, 150), 15 * 10**399 + 298)

    def test_rejects_negative_arguments_even_when_other_argument_is_zero(self):
        for per_100g, grams in ((-1, 0), (0, -1)):
            with self.subTest(per_100g=per_100g, grams=grams):
                with self.assertRaises(ValueError):
                    weighed_price(per_100g, grams)

    def test_rejects_non_integer_arguments_even_when_other_argument_is_zero(self):
        for value in (True, False, 1.0, "1", None):
            for per_100g, grams in ((value, 0), (0, value)):
                with self.subTest(per_100g=per_100g, grams=grams):
                    with self.assertRaises(TypeError):
                        weighed_price(per_100g, grams)
