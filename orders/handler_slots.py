"""15分枠の開始分を求める。"""

from .validation import integer


def slot_start(minute: int) -> int:
    """0時からの経過分が属する15分枠の開始分を返す。"""
    return (integer(minute, 0, 1439) // 15) * 15
