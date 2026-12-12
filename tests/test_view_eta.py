import unittest

from orders.view_eta import eta_label


class EtaLabelTests(unittest.TestCase):
    def test_formats_same_day_and_next_day(self):
        cases = (
            (0, 0, "00:00"),
            (65, 10, "01:15"),
            (1438, 1, "23:59"),
            (1439, 0, "23:59"),
            (1439, 1, "翌日 00:00"),
            (1439, 2, "翌日 00:01"),
            (60, 1440, "翌日 01:00"),
            (1439, 1440, "翌日 23:59"),
        )
        for now, delay, expected in cases:
            with self.subTest(now=now, delay=delay):
                self.assertEqual(eta_label(now, delay), expected)

    def test_rejects_out_of_range_arguments(self):
        for now, delay in ((-1, 0), (1440, 0), (0, -1), (0, 1441)):
            with self.subTest(now=now, delay=delay):
                with self.assertRaises(ValueError):
                    eta_label(now, delay)

    def test_rejects_boolean_and_non_integer_arguments(self):
        for value in (False, True, 1.0, "1", None):
            with self.subTest(argument="now", value=value):
                with self.assertRaises(TypeError):
                    eta_label(value, 0)
            with self.subTest(argument="delay", value=value):
                with self.assertRaises(TypeError):
                    eta_label(0, value)
