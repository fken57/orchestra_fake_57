import unittest

from orders.view_duration import duration_label


class DurationLabelTests(unittest.TestCase):
    def test_formats_total_minutes_and_remaining_seconds(self):
        cases = (
            (0, "00:00"),
            (59, "00:59"),
            (60, "01:00"),
            (125, "02:05"),
            (3599, "59:59"),
            (3600, "60:00"),
            (6001, "100:01"),
        )
        for seconds, expected in cases:
            with self.subTest(seconds=seconds):
                self.assertEqual(duration_label(seconds), expected)

    def test_formats_very_large_durations(self):
        self.assertEqual(duration_label(60 * 10**5000 + 1), "1" + "0" * 5000 + ":01")

    def test_rejects_negative_seconds(self):
        with self.assertRaises(ValueError):
            duration_label(-1)

    def test_rejects_non_integers_and_booleans(self):
        for seconds in (True, False, 60.0, "60", None):
            with self.subTest(seconds=seconds):
                with self.assertRaises(TypeError):
                    duration_label(seconds)
