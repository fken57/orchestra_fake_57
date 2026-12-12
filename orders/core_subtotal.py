"""明細の小計を円単位で計算する。"""

from orders.validation import integer


def subtotal(unit_price: int, quantity: int) -> int:
    """0円以上の単価と1〜99の数量から小計を返す。"""
    unit_price = integer(unit_price, minimum=0)
    quantity = integer(quantity, minimum=1, maximum=99)
    return unit_price * quantity
