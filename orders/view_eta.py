"""受取予定時刻の表示。"""

from .validation import integer
from .view_clock import format_clock


_MINUTES_PER_DAY = 24 * 60


def eta_label(now: int, delay: int) -> str:
    integer(now, 0, _MINUTES_PER_DAY - 1)
    integer(delay, 0, _MINUTES_PER_DAY)

    days, minutes = divmod(now + delay, _MINUTES_PER_DAY)
    clock = format_clock(minutes)
    if days:
        return f"翌日 {clock}"
    return clock
