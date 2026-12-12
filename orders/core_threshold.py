"""送料無料までの不足額を計算する。"""

from orders.validation import integer


def shipping_gap(subtotal: int) -> int:
    """小計が3,000円に達するまでの不足額を円単位で返す。"""
    subtotal = integer(subtotal, 0)
    return max(0, 3000 - subtotal)
