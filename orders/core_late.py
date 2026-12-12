"""貸出延長料金の計算。"""

from orders.validation import integer


def extension_fee(minutes: int) -> int:
    """超過時間に応じた延長料金を円単位で返す。"""
    billable_minutes = max(0, integer(minutes, minimum=0) - 10)
    billing_periods = (billable_minutes + 14) // 15
    return min(billing_periods * 50, 300)
