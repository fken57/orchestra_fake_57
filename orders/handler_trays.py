"""配膳に必要なトレー数を計算する。"""

from .validation import integer


def tray_count(items: int, capacity: int) -> int:
    """すべての料理を運ぶために必要な最小トレー数を返す。"""
    items = integer(items, minimum=0)
    capacity = integer(capacity, minimum=1)
    return (items + capacity - 1) // capacity
