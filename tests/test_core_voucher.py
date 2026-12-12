import unittest

from orders.core_voucher import after_voucher


class AfterVoucherTests(unittest.TestCase):
    def test_subtracts_face_value_from_total(self):
        self.assertEqual(after_voucher(800, 300), 500)

    def test_handles_totals_at_face_value_boundary(self):
        for total, expected in ((299, 0), (300, 0), (301, 1)):
            with self.subTest(total=total):
                self.assertEqual(after_voucher(total, 300), expected)

    def test_returns_zero_when_face_value_exceeds_total(self):
        for total, face in ((200, 300), (0, 300)):
            with self.subTest(total=total, face=face):
                self.assertEqual(after_voucher(total, face), 0)

    def test_accepts_minimum_face_value(self):
        self.assertEqual(after_voucher(2, 1), 1)

    def test_rejects_out_of_range_amounts(self):
        for total, face in ((-1, 300), (0, 0), (800, -1)):
            with self.subTest(total=total, face=face):
                with self.assertRaises(ValueError):
                    after_voucher(total, face)

    def test_rejects_non_integer_total(self):
        for total in (True, False, 800.0, "800", None):
            with self.subTest(total=total):
                with self.assertRaises(TypeError):
                    after_voucher(total, 300)

    def test_rejects_non_integer_face_value(self):
        for face in (True, False, 300.0, "300", None):
            with self.subTest(face=face):
                with self.assertRaises(TypeError):
                    after_voucher(0, face)
