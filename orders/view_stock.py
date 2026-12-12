"""在庫残数に応じた表示ラベル。"""

from .validation import integer


def stock_label(remaining: int) -> str:
    remaining = integer(remaining, minimum=0)
    if remaining == 0:
        return "売切"
    if remaining <= 3:
        return "残りわずか"
    return "販売中"
