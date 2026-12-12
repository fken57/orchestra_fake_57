import unittest

from orders.handler_priority import queue_priority


class QueuePriorityTests(unittest.TestCase):
    def test_priority_by_waited_minutes(self) -> None:
        for waited, expected in ((0, 0), (9, 0), (10, 1), (19, 1), (20, 2), (1000, 2)):
            with self.subTest(waited=waited):
                self.assertEqual(queue_priority(waited), expected)

    def test_negative_wait_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            queue_priority(-1)

    def test_non_integer_wait_raises_type_error(self) -> None:
        for waited in (False, True, 10.0, "10", None):
            with self.subTest(waited=waited):
                with self.assertRaises(TypeError):
                    queue_priority(waited)
