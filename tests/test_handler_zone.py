import unittest

from orders.handler_zone import delivery_zone


class DeliveryZoneTests(unittest.TestCase):
    def test_classifies_distances(self) -> None:
        for meters, expected in ((500, "近距離"), (2000, "通常"), (4000, "対象外")):
            with self.subTest(meters=meters):
                self.assertEqual(delivery_zone(meters), expected)

    def test_classifies_boundary_distances(self) -> None:
        cases = (
            (0, "近距離"),
            (1000, "近距離"),
            (1001, "通常"),
            (3000, "通常"),
            (3001, "対象外"),
        )
        for meters, expected in cases:
            with self.subTest(meters=meters):
                self.assertEqual(delivery_zone(meters), expected)

    def test_rejects_negative_distance(self) -> None:
        with self.assertRaises(ValueError):
            delivery_zone(-1)

    def test_rejects_bool_and_non_integer_distances(self) -> None:
        for meters in (False, True, 1000.0, "1000", None):
            with self.subTest(meters=meters):
                with self.assertRaises(TypeError):
                    delivery_zone(meters)
