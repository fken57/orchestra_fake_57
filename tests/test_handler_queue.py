import unittest

from orders.handler_queue import counter_for


class CounterForTests(unittest.TestCase):
    def test_assigns_three_counters_in_order(self) -> None:
        for ticket, expected in ((1, 1), (3, 3), (4, 1), (8, 2)):
            with self.subTest(ticket=ticket):
                self.assertEqual(counter_for(ticket, 3), expected)

    def test_assigns_only_counter_when_there_is_one(self) -> None:
        self.assertEqual(counter_for(1, 1), 1)
        self.assertEqual(counter_for(8, 1), 1)

    def test_wraps_after_twelfth_counter(self) -> None:
        self.assertEqual(counter_for(12, 12), 12)
        self.assertEqual(counter_for(13, 12), 1)

    def test_rejects_ticket_below_one(self) -> None:
        for ticket in (0, -1):
            with self.subTest(ticket=ticket):
                with self.assertRaises(ValueError):
                    counter_for(ticket, 3)

    def test_rejects_counter_count_out_of_range(self) -> None:
        for counters in (0, 13):
            with self.subTest(counters=counters):
                with self.assertRaises(ValueError):
                    counter_for(1, counters)

    def test_rejects_invalid_ticket_types(self) -> None:
        for ticket in (True, False, 1.0, "1", None):
            with self.subTest(ticket=ticket):
                with self.assertRaises(TypeError):
                    counter_for(ticket, 3)

    def test_rejects_invalid_counter_count_types(self) -> None:
        for counters in (True, False, 3.0, "3", None):
            with self.subTest(counters=counters):
                with self.assertRaises(TypeError):
                    counter_for(1, counters)
