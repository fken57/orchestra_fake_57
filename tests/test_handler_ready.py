import unittest

from orders.handler_ready import ready_after


class ReadyAfterTests(unittest.TestCase):
    def test_wait_includes_own_cooking_cycle(self):
        for ahead, expected in ((0, 5), (2, 5), (3, 10), (6, 15)):
            with self.subTest(ahead=ahead):
                self.assertEqual(ready_after(ahead, 3, 5), expected)

    def test_accepts_boundary_values_and_large_queue(self):
        cases = (
            (0, 1, 1, 1),
            (1, 1, 60, 120),
            (9, 10, 60, 60),
            (10, 10, 60, 120),
            (10**30, 1, 1, 10**30 + 1),
        )
        for ahead, parallel, cycle, expected in cases:
            with self.subTest(ahead=ahead, parallel=parallel, cycle=cycle):
                self.assertEqual(ready_after(ahead, parallel, cycle), expected)

    def test_rejects_out_of_range_integers(self):
        cases = ((-1, 3, 5), (0, 0, 5), (0, 11, 5), (0, 3, 0), (0, 3, 61))
        for ahead, parallel, cycle in cases:
            with self.subTest(ahead=ahead, parallel=parallel, cycle=cycle):
                with self.assertRaises(ValueError):
                    ready_after(ahead, parallel, cycle)

    def test_rejects_booleans_and_non_integers_for_each_argument(self):
        valid_arguments = {"ahead": 0, "parallel": 3, "cycle": 5}
        for argument in valid_arguments:
            for value in (False, True, 1.0, "1", None):
                with self.subTest(argument=argument, value=value):
                    arguments = {**valid_arguments, argument: value}
                    with self.assertRaises(TypeError):
                        ready_after(**arguments)
