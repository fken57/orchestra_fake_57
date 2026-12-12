"""持ち帰り袋の料金を計算する。"""

from .validation import integer


def bag_cost(items: int) -> int:
    """商品を最大4個ずつ詰めるのに必要な袋の料金を円で返す。"""
    item_count = integer(items, 0)
    bags = (item_count + 3) // 4
    return bags * 5
