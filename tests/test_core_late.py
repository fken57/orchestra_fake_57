import unittest

from orders.core_late import extension_fee


class ExtensionFeeTests(unittest.TestCase):
    def test_fee_at_billing_boundaries(self) -> None:
        cases = (
            (0, 0),
            (10, 0),
            (11, 50),
            (20, 50),
            (25, 50),
            (26, 100),
            (85, 250),
            (86, 300),
            (101, 300),
            (102, 300),
        )
        for minutes, expected_fee in cases:
            with self.subTest(minutes=minutes):
                self.assertEqual(extension_fee(minutes), expected_fee)

    def test_fee_is_capped_for_large_integers(self) -> None:
        self.assertEqual(extension_fee(10**100), 300)

    def test_negative_minutes_raise_value_error(self) -> None:
        with self.assertRaises(ValueError):
            extension_fee(-1)

    def test_invalid_types_raise_type_error(self) -> None:
        for minutes in (False, True, 11.0, "11", None):
            with self.subTest(minutes=minutes):
                with self.assertRaises(TypeError):
                    extension_fee(minutes)


if __name__ == "__main__":
    unittest.main()
