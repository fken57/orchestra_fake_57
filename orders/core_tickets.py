"""回数券の使用枚数を計算する。"""

from orders.validation import integer


def redeem_tickets(available: int, requested: int) -> tuple[int, int]:
    """所持枚数を上限に使い、使用枚数と残枚数を返す。"""
    integer(available, 0)
    integer(requested, 0)
    used = min(available, requested)
    return used, available - used
