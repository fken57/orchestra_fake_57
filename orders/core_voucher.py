"""定額券の適用後の支払額を計算する。"""

from orders.validation import integer


def after_voucher(total: int, face: int) -> int:
    """合計から券面額を引き、支払額の下限を0円とする。"""
    return max(0, integer(total, minimum=0) - integer(face, minimum=1))
