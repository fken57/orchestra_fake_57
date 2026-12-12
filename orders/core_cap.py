"""日次販売上限までの残数を計算する。"""

from .validation import integer


def remaining_quota(limit: int, sold: int) -> int:
    """日次販売上限まで追加で販売できる数量を返す。"""
    limit = integer(limit, 0)
    sold = integer(sold, 0)
    return max(limit - sold, 0)
