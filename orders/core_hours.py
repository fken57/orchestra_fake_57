"""受付時刻の判定。時刻は午前0時からの経過分。"""

from .validation import integer


def is_open(minute: int) -> bool:
    integer(minute, 0, 1439)
    return 660 <= minute <= 1200
