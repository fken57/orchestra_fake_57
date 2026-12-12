"""予約の取置期限を判定する。"""

from orders.validation import integer


def is_expired(reserved_at: int, now: int) -> bool:
    """予約から30分以上経過している場合に True を返す。"""
    integer(reserved_at, 0)
    integer(now, 0)
    if now < reserved_at:
        raise ValueError("現在時刻は予約時刻以降を指定してください")
    return now - reserved_at >= 30
