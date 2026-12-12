import unittest

from orders.handler_pickup import parse_pickup


class ParsePickupTest(unittest.TestCase):
    def test_converts_valid_pickup_codes(self) -> None:
        for code, expected in (("0001", 1), ("0123", 123), ("9999", 9999)):
            with self.subTest(code=code):
                self.assertEqual(parse_pickup(code), expected)

    def test_rejects_zero(self) -> None:
        with self.assertRaises(ValueError):
            parse_pickup("0000")

    def test_rejects_invalid_formats(self) -> None:
        for code in (
            "１２３４",
            "00０1",
            " 001",
            "001 ",
            "00 1",
            "+001",
            "-001",
            "0001\n",
            "001",
            "00001",
            "",
        ):
            with self.subTest(code=code):
                with self.assertRaises(ValueError):
                    parse_pickup(code)

    def test_rejects_non_string_arguments(self) -> None:
        for code in (1234, True, 1234.0, b"0123", None):
            with self.subTest(code=code):
                with self.assertRaises(TypeError):
                    parse_pickup(code)
