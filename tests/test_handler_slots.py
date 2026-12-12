import unittest

from orders.handler_slots import slot_start


class TestSlotStart(unittest.TestCase):
    def test_rounds_down_within_slot(self):
        for minute, expected in ((16, 15), (67, 60)):
            with self.subTest(minute=minute):
                self.assertEqual(slot_start(minute), expected)

    def test_slot_and_day_boundaries(self):
        for minute, expected in ((0, 0), (14, 0), (15, 15), (1439, 1425)):
            with self.subTest(minute=minute):
                self.assertEqual(slot_start(minute), expected)

    def test_rejects_minutes_outside_day(self):
        for minute in (-1, 1440):
            with self.subTest(minute=minute):
                with self.assertRaises(ValueError):
                    slot_start(minute)

    def test_rejects_invalid_types(self):
        for minute in (False, True, 15.0, "15", None):
            with self.subTest(minute=minute):
                with self.assertRaises(TypeError):
                    slot_start(minute)
