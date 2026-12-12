"""返却容器の預り残高を計算する。"""

from .validation import integer


def deposit_balance(issued: int, returned: int) -> int:
    """未返却の容器1個につき100円の預り残高を返す。"""
    integer(issued, 0, 99)
    integer(returned, 0, issued)
    return (issued - returned) * 100
