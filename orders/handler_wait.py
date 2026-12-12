"""注文の待ち時間を計算する。"""

from .validation import integer


def round_wait(minutes: int) -> int:
    """待ち時間を5分単位に切り上げる。"""
    minutes = integer(minutes, minimum=0)
    return ((minutes + 4) // 5) * 5
