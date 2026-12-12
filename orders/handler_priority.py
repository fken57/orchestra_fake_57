"""注文の待機時間から優先度を判定する。"""

from orders.validation import integer


def queue_priority(waited: int) -> int:
    """待機分数に応じて優先度を0から2で返す。"""
    waited = integer(waited, minimum=0)
    if waited < 10:
        return 0
    if waited < 20:
        return 1
    return 2
