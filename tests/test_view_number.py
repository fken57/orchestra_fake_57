import unittest

from orders.view_number import order_number


class OrderNumberTests(unittest.TestCase):
    def test_formats_order_numbers_as_four_digits(self) -> None:
        for number, expected in ((1, "0001"), (42, "0042"), (9999, "9999")):
            with self.subTest(number=number):
                self.assertEqual(order_number(number), expected)

    def test_rejects_numbers_outside_the_allowed_range(self) -> None:
        for number in (0, 10000):
            with self.subTest(number=number):
                with self.assertRaises(ValueError):
                    order_number(number)

    def test_rejects_booleans_and_non_integers(self) -> None:
        for number in (True, False, 42.0, "42", None):
            with self.subTest(number=number):
                with self.assertRaises(TypeError):
                    order_number(number)
