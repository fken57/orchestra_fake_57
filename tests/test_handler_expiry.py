import unittest

from orders.handler_expiry import is_expired


class IsExpiredTests(unittest.TestCase):
    def test_returns_false_before_thirty_minutes(self):
        self.assertIs(is_expired(100, 100), False)
        self.assertIs(is_expired(100, 129), False)

    def test_returns_true_at_and_after_thirty_minutes(self):
        self.assertIs(is_expired(100, 130), True)
        self.assertIs(is_expired(0, 31), True)

    def test_counts_elapsed_minutes_across_midnight(self):
        self.assertIs(is_expired(1439, 1468), False)
        self.assertIs(is_expired(1439, 1469), True)

    def test_rejects_current_time_before_reservation(self):
        with self.assertRaises(ValueError):
            is_expired(100, 99)

    def test_rejects_negative_times(self):
        for reserved_at, now in ((-1, 0), (0, -1)):
            with self.subTest(reserved_at=reserved_at, now=now):
                with self.assertRaises(ValueError):
                    is_expired(reserved_at, now)

    def test_rejects_booleans_and_non_integer_times(self):
        for value in (True, False, 1.0, "1", None):
            with self.subTest(reserved_at=value):
                with self.assertRaises(TypeError):
                    is_expired(value, 30)
            with self.subTest(now=value):
                with self.assertRaises(TypeError):
                    is_expired(0, value)
