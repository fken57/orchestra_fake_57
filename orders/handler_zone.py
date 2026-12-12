"""配達距離を担当エリアに分類する。"""

from .validation import integer


def delivery_zone(meters: int) -> str:
    """メートル単位の配達距離に対応するエリア名を返す。"""
    meters = integer(meters, minimum=0)
    if meters <= 1000:
        return "近距離"
    if meters <= 3000:
        return "通常"
    return "対象外"
