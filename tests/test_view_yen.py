import unittest

from orders.view_yen import format_yen


class FormatYenTests(unittest.TestCase):
    def test_formats_nonnegative_integers(self):
        cases = (
            (0, "0円"),
            (999, "999円"),
            (1000, "1,000円"),
            (1234567, "1,234,567円"),
        )
        for amount, expected in cases:
            with self.subTest(amount=amount):
                self.assertEqual(format_yen(amount), expected)

    def test_rejects_negative_integer(self):
        with self.assertRaises(ValueError):
            format_yen(-1)

    def test_rejects_invalid_types(self):
        for amount in (False, True, 1000.0, "1000", None):
            with self.subTest(amount=amount):
                with self.assertRaises(TypeError):
                    format_yen(amount)
