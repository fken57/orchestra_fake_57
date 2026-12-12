import unittest

from orders.core_pack import bag_cost


class BagCostTests(unittest.TestCase):
    def test_cost_at_bag_boundaries(self):
        for items, expected in ((0, 0), (1, 5), (4, 5), (5, 10), (8, 10)):
            with self.subTest(items=items):
                self.assertEqual(bag_cost(items), expected)

    def test_large_count_preserves_integer_precision(self):
        cost = bag_cost(10**18 + 1)
        self.assertIs(type(cost), int)
        self.assertEqual(cost, 1_250_000_000_000_000_005)

    def test_negative_count_raises_value_error(self):
        with self.assertRaises(ValueError):
            bag_cost(-1)

    def test_non_integer_count_raises_type_error(self):
        for items in (True, False, 1.0, "1", None):
            with self.subTest(items=items):
                with self.assertRaises(TypeError):
                    bag_cost(items)
