import unittest

from orders.core_split import split_bill


class SplitBillTests(unittest.TestCase):
    def test_splits_evenly_when_there_is_no_remainder(self):
        self.assertEqual(split_bill(12, 3), [4, 4, 4])

    def test_distributes_remainder_to_people_at_the_front(self):
        self.assertEqual(split_bill(1000, 3), [334, 333, 333])
        self.assertEqual(split_bill(2, 4), [1, 1, 0, 0])

    def test_preserves_headcount_and_total_at_boundaries(self):
        cases = (
            (101, 1, [101]),
            (43, 20, [3] * 3 + [2] * 17),
            (0, 4, [0, 0, 0, 0]),
        )
        for total, people, expected in cases:
            with self.subTest(total=total, people=people):
                shares = split_bill(total, people)
                self.assertEqual(shares, expected)
                self.assertEqual(len(shares), people)
                self.assertEqual(sum(shares), total)

    def test_rejects_values_outside_the_allowed_ranges(self):
        for total, people in ((-1, 3), (100, 0), (100, 21)):
            with self.subTest(total=total, people=people):
                with self.assertRaises(ValueError):
                    split_bill(total, people)

    def test_rejects_bools_and_other_non_integer_arguments(self):
        for value in (False, True, 1.0, "1", None):
            with self.subTest(total=value):
                with self.assertRaises(TypeError):
                    split_bill(value, 3)
            with self.subTest(people=value):
                with self.assertRaises(TypeError):
                    split_bill(100, value)
