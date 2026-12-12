import unittest

from orders.view_progress import progress_label


class ProgressLabelTests(unittest.TestCase):
    def test_formats_truncated_percentage(self):
        for done, total, expected in ((0, 5, "0%"), (2, 3, "66%"), (5, 5, "100%")):
            with self.subTest(done=done, total=total):
                self.assertEqual(progress_label(done, total), expected)

    def test_accepts_minimum_total(self):
        self.assertEqual(progress_label(0, 1), "0%")
        self.assertEqual(progress_label(1, 1), "100%")

    def test_stays_below_full_completion_with_large_total(self):
        total = 10**100
        self.assertEqual(progress_label(total - 1, total), "99%")

    def test_rejects_out_of_range_counts(self):
        for done, total in ((0, 0), (0, -1), (-1, 5), (6, 5)):
            with self.subTest(done=done, total=total):
                with self.assertRaises(ValueError):
                    progress_label(done, total)

    def test_rejects_non_integer_done(self):
        for done in (True, False, 1.0, "1", None):
            with self.subTest(done=done):
                with self.assertRaises(TypeError):
                    progress_label(done, 5)

    def test_rejects_non_integer_total(self):
        for total in (True, False, 1.0, "1", None):
            with self.subTest(total=total):
                with self.assertRaises(TypeError):
                    progress_label(0, total)
