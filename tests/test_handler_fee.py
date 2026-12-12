import unittest

from orders.handler_fee import service_fee


class TestServiceFee(unittest.TestCase):
    def test_returns_fee_for_supported_methods(self) -> None:
        for method, expected in (("pickup", 0), ("delivery", 350)):
            with self.subTest(method=method):
                fee = service_fee(method)
                self.assertIs(type(fee), int)
                self.assertEqual(fee, expected)

    def test_rejects_unsupported_strings(self) -> None:
        for method in ("", "shipping", "PICKUP", "DELIVERY", " pickup", "delivery ", " "):
            with self.subTest(method=method):
                with self.assertRaises(ValueError):
                    service_fee(method)

    def test_rejects_non_strings(self) -> None:
        for method in (None, 0, True, b"pickup", ["delivery"]):
            with self.subTest(method=method):
                with self.assertRaises(TypeError):
                    service_fee(method)
