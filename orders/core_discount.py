"""明細の会員割引を計算する。"""

from .core_subtotal import subtotal
from .validation import integer


def discounted_total(unit_price: int, quantity: int, percent: int) -> int:
    """小計から、円未満を切り捨てた割引額を引く。"""
    total = subtotal(unit_price, quantity)
    rate = integer(percent, minimum=0, maximum=100)
    return total - total * rate // 100
