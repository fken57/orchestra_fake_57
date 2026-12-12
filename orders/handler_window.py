"""予約受付時間帯の判定。"""

from orders.validation import integer


def within_window(now: int, start: int, end: int) -> bool:
    """開始を含み、終了を含まない受付時間帯を判定する。"""
    integer(now, 0, 1439)
    integer(start, 0, 1439)
    integer(end, 0, 1439)

    if start <= end:
        return start <= now < end
    return start <= now or now < end
