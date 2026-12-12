import unittest

from orders.view_method_fee import fee_label


class FeeLabelTests(unittest.TestCase):
    def test_pickup_is_free(self) -> None:
        self.assertEqual(fee_label("pickup"), "手数料無料")

    def test_delivery_shows_fee_in_yen(self) -> None:
        self.assertEqual(fee_label("delivery"), "手数料 350円")

    def test_invalid_method_strings_raise_value_error(self) -> None:
        for method in ("unknown", "", " ", " pickup", "delivery ", "PICKUP", "DELIVERY"):
            with self.subTest(method=method):
                with self.assertRaises(ValueError):
                    fee_label(method)

    def test_non_string_methods_raise_type_error(self) -> None:
        for method in (0, True, None, b"pickup"):
            with self.subTest(method=method):
                with self.assertRaises(TypeError):
                    fee_label(method)
