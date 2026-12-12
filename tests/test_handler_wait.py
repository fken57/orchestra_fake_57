import unittest

from orders.handler_wait import round_wait


class RoundWaitTests(unittest.TestCase):
    def test_rounds_up_to_multiple_of_five(self):
        for minutes, expected in (
            (0, 0),
            (1, 5),
            (5, 5),
            (6, 10),
            (10**20 + 1, 10**20 + 5),
        ):
            with self.subTest(minutes=minutes):
                self.assertEqual(round_wait(minutes), expected)

    def test_rejects_negative_minutes(self):
        with self.assertRaises(ValueError):
            round_wait(-1)

    def test_rejects_booleans_and_non_integers(self):
        for minutes in (True, False, 1.0, "1", None):
            with self.subTest(minutes=minutes):
                with self.assertRaises(TypeError):
                    round_wait(minutes)
