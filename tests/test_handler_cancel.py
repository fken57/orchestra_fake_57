import unittest

from orders.handler_cancel import can_cancel


class TestCanCancel(unittest.TestCase):
    def test_known_statuses(self):
        for status, expected in (
            ("received", True),
            ("queued", True),
            ("cooking", False),
            ("ready", False),
            ("completed", False),
        ):
            with self.subTest(status=status):
                self.assertIs(can_cancel(status), expected)

    def test_invalid_status_strings(self):
        for status in ("", "unknown", "RECEIVED", " received", "received ", " received "):
            with self.subTest(status=status):
                with self.assertRaises(ValueError):
                    can_cancel(status)

    def test_non_string_statuses(self):
        for status in (None, 0, True, b"received"):
            with self.subTest(status=status):
                with self.assertRaises(TypeError):
                    can_cancel(status)
