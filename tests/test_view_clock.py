import unittest

from orders.view_clock import format_clock


class FormatClockTests(unittest.TestCase):
    def test_formats_minutes(self):
        for minute, expected in ((0, "00:00"), (65, "01:05"), (1439, "23:59")):
            with self.subTest(minute=minute):
                self.assertEqual(format_clock(minute), expected)

    def test_rejects_minutes_outside_range(self):
        for minute in (-1, 1440):
            with self.subTest(minute=minute):
                with self.assertRaises(ValueError):
                    format_clock(minute)

    def test_rejects_non_integer_minutes(self):
        for minute in (False, True, 65.0, "65", None):
            with self.subTest(minute=minute):
                with self.assertRaises(TypeError):
                    format_clock(minute)
