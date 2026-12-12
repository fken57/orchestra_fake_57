"""同時調理を考慮した受取予定時間。"""

from orders.validation import integer


def ready_after(ahead: int, parallel: int, cycle: int) -> int:
    """列の末尾に加わってから注文ができあがるまでの分数を返す。"""
    integer(ahead, 0)
    integer(parallel, 1, 10)
    integer(cycle, 1, 60)
    return (ahead // parallel + 1) * cycle
