import unittest

from orders.core_tickets import redeem_tickets


class RedeemTicketsTests(unittest.TestCase):
    def test_returns_used_and_remaining_tickets(self) -> None:
        cases = (
            (5, 2, (2, 3)),
            (2, 5, (2, 0)),
            (5, 0, (0, 5)),
            (0, 0, (0, 0)),
            (0, 5, (0, 0)),
            (5, 5, (5, 0)),
        )
        for available, requested, expected in cases:
            with self.subTest(available=available, requested=requested):
                self.assertEqual(redeem_tickets(available, requested), expected)

    def test_rejects_negative_ticket_counts(self) -> None:
        for available, requested in ((-1, 0), (0, -1)):
            with self.subTest(available=available, requested=requested):
                with self.assertRaises(ValueError):
                    redeem_tickets(available, requested)

    def test_rejects_non_integer_ticket_counts(self) -> None:
        for invalid in (False, True, 1.0, "1", None):
            with self.subTest(argument="available", invalid=invalid):
                with self.assertRaises(TypeError):
                    redeem_tickets(invalid, 0)
            with self.subTest(argument="requested", invalid=invalid):
                with self.assertRaises(TypeError):
                    redeem_tickets(0, invalid)
