"""受付番号に応じて窓口を巡回割当する。"""

from orders.validation import integer


def counter_for(ticket: int, counters: int) -> int:
    """受付番号を1から窓口数までの窓口番号に割り当てる。"""
    integer(ticket, 1)
    integer(counters, 1, 12)
    return (ticket - 1) % counters + 1
