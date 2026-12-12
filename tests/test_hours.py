import unittest

from orders.core_hours import is_open


class HoursTests(unittest.TestCase):
    def test_before_open(self):
        self.assertFalse(is_open(659))

    def test_midday(self):
        self.assertTrue(is_open(720))

    def test_after_close(self):
        self.assertFalse(is_open(1201))

    def test_invalid_time(self):
        for n in (-1, 1440):
            with self.subTest(n=n), self.assertRaises(ValueError):
                is_open(n)
