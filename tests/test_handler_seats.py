import unittest

from orders.handler_seats import tables_needed


class TablesNeededTests(unittest.TestCase):
    def test_returns_minimum_number_of_tables(self) -> None:
        cases = (
            (0, 4, 0),
            (4, 4, 1),
            (5, 4, 2),
            (25, 12, 3),
            (3, 1, 3),
            (2**53 + 1, 2, 2**52 + 1),
        )
        for guests, seats_per_table, expected in cases:
            with self.subTest(guests=guests, seats_per_table=seats_per_table):
                self.assertEqual(tables_needed(guests, seats_per_table), expected)

    def test_rejects_negative_guest_count(self) -> None:
        with self.assertRaises(ValueError):
            tables_needed(-1, 4)

    def test_rejects_invalid_seats_even_with_no_guests(self) -> None:
        for seats_per_table in (0, 13):
            with self.subTest(seats_per_table=seats_per_table):
                with self.assertRaises(ValueError):
                    tables_needed(0, seats_per_table)

    def test_rejects_bool_and_non_integer_arguments(self) -> None:
        for value in (False, True, 1.0, "1"):
            with self.subTest(argument="guests", value=value):
                with self.assertRaises(TypeError):
                    tables_needed(value, 4)
            with self.subTest(argument="seats_per_table", value=value):
                with self.assertRaises(TypeError):
                    tables_needed(0, value)
