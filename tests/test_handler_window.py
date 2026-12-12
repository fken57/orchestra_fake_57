import unittest

from orders.handler_window import within_window


class WithinWindowTests(unittest.TestCase):
    def test_overnight_window(self):
        for now, expected in (
            (1320, True),
            (1439, True),
            (0, True),
            (119, True),
            (120, False),
            (1319, False),
        ):
            with self.subTest(now=now):
                self.assertIs(within_window(now, 1320, 120), expected)

    def test_same_day_window(self):
        for now, expected in (
            (539, False),
            (540, True),
            (1019, True),
            (1020, False),
        ):
            with self.subTest(now=now):
                self.assertIs(within_window(now, 540, 1020), expected)

    def test_equal_start_and_end(self):
        for boundary in (0, 540, 1439):
            for now in (0, 540, 1439):
                with self.subTest(now=now, boundary=boundary):
                    self.assertIs(within_window(now, boundary, boundary), False)

    def test_each_argument_rejects_out_of_range_minutes(self):
        for argument in ("now", "start", "end"):
            for invalid in (-1, 1440):
                with self.subTest(argument=argument, value=invalid):
                    minutes = {"now": 540, "start": 540, "end": 540}
                    minutes[argument] = invalid
                    with self.assertRaises(ValueError):
                        within_window(**minutes)

    def test_each_argument_rejects_non_integer_minutes(self):
        for argument in ("now", "start", "end"):
            for invalid in (False, True, 540.0, "540", None):
                with self.subTest(argument=argument, value=invalid):
                    minutes = {"now": 540, "start": 540, "end": 540}
                    minutes[argument] = invalid
                    with self.assertRaises(TypeError):
                        within_window(**minutes)
