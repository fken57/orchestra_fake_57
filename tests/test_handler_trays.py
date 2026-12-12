import unittest

from orders.handler_trays import tray_count


class TrayCountTests(unittest.TestCase):
    def test_returns_minimum_number_of_trays(self):
        for items, capacity, expected in (
            (0, 4, 0),
            (3, 4, 1),
            (4, 4, 1),
            (5, 4, 2),
            (3, 1, 3),
            (2**60 + 1, 4, 2**58 + 1),
        ):
            with self.subTest(items=items, capacity=capacity):
                result = tray_count(items, capacity)
                self.assertEqual(result, expected)
                self.assertIs(type(result), int)

    def test_rejects_out_of_range_arguments(self):
        for items, capacity in ((-1, 4), (0, 0), (1, 0), (1, -1)):
            with self.subTest(items=items, capacity=capacity):
                with self.assertRaises(ValueError):
                    tray_count(items, capacity)

    def test_rejects_boolean_and_non_integer_arguments(self):
        for value in (True, False, 1.0, "1", None):
            with self.subTest(argument="items", value=value):
                with self.assertRaises(TypeError):
                    tray_count(value, 4)
            with self.subTest(argument="capacity", value=value):
                with self.assertRaises(TypeError):
                    tray_count(0, value)
