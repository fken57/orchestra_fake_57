import unittest

from orders.core_invoice import invoice


class InvoiceTests(unittest.TestCase):
    def test_adds_delivery_fee_to_discounted_total(self) -> None:
        self.assertEqual(invoice(101, 1, 10, "delivery"), 441)

    def test_keeps_delivery_fee_at_full_discount(self) -> None:
        self.assertEqual(invoice(101, 1, 100, "delivery"), 350)

    def test_pickup_uses_discounted_total(self) -> None:
        self.assertEqual(invoice(101, 3, 25, "pickup"), 228)

    def test_zero_discount_keeps_subtotal_and_fee(self) -> None:
        self.assertEqual(invoice(101, 2, 0, "delivery"), 552)

    def test_accepts_quantity_boundaries(self) -> None:
        for quantity, expected in ((1, 101), (99, 9999)):
            with self.subTest(quantity=quantity):
                self.assertEqual(invoice(101, quantity, 0, "pickup"), expected)

    def test_propagates_range_errors(self) -> None:
        for unit_price, quantity, percent in (
            (-1, 1, 10),
            (101, 0, 10),
            (101, 100, 10),
            (101, 1, -1),
            (101, 1, 101),
        ):
            with self.subTest(unit_price=unit_price, quantity=quantity, percent=percent):
                with self.assertRaises(ValueError):
                    invoice(unit_price, quantity, percent, "pickup")

    def test_propagates_numeric_type_errors(self) -> None:
        for value in (False, True, 1.0, "1", None):
            with self.subTest(argument="unit_price", value=value):
                with self.assertRaises(TypeError):
                    invoice(value, 1, 10, "pickup")
            with self.subTest(argument="quantity", value=value):
                with self.assertRaises(TypeError):
                    invoice(101, value, 10, "pickup")
            with self.subTest(argument="percent", value=value):
                with self.assertRaises(TypeError):
                    invoice(101, 1, value, "pickup")

    def test_propagates_service_fee_errors(self) -> None:
        with self.assertRaises(ValueError):
            invoice(101, 1, 10, "shipping")
        with self.assertRaises(TypeError):
            invoice(101, 1, 10, None)
