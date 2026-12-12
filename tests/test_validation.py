import unittest

from orders.validation import integer


class IntegerTests(unittest.TestCase):
    def test_inclusive_bounds(self):
        for n in (0, 5, 10):
            self.assertEqual(integer(n, 0, 10), n)

    def test_unbounded_maximum(self):
        self.assertEqual(integer(10**30, 1), 10**30)

    def test_type(self):
        for n in (True, False, 0.0, "1", None):
            with self.subTest(n=n), self.assertRaises(TypeError):
                integer(n, 0)

    def test_range(self):
        for n in (-1, 11):
            with self.subTest(n=n), self.assertRaises(ValueError):
                integer(n, 0, 10)
