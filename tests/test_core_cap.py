import unittest

from orders.core_cap import remaining_quota


class RemainingQuotaTests(unittest.TestCase):
    def test_remaining_quota(self) -> None:
        for limit, sold, expected in ((10, 0, 10), (10, 9, 1)):
            with self.subTest(limit=limit, sold=sold):
                self.assertEqual(remaining_quota(limit, sold), expected)

    def test_remaining_quota_at_or_above_limit(self) -> None:
        for limit, sold in ((10, 10), (10, 11), (0, 0)):
            with self.subTest(limit=limit, sold=sold):
                self.assertEqual(remaining_quota(limit, sold), 0)

    def test_negative_arguments_raise_value_error(self) -> None:
        for limit, sold in ((-1, 0), (0, -1)):
            with self.subTest(limit=limit, sold=sold):
                with self.assertRaises(ValueError):
                    remaining_quota(limit, sold)

    def test_invalid_argument_types_raise_type_error(self) -> None:
        for value in (True, False, 1.0, "1", None):
            with self.subTest(argument="limit", value=value):
                with self.assertRaises(TypeError):
                    remaining_quota(value, 0)
            with self.subTest(argument="sold", value=value):
                with self.assertRaises(TypeError):
                    remaining_quota(0, value)
