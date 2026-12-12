"""調理時間の表示。"""

from decimal import Decimal

from orders.validation import integer


def duration_label(seconds: int) -> str:
    """非負の秒数を総分数と残り秒の表示に変換する。"""
    minutes, remaining_seconds = divmod(integer(seconds, minimum=0), 60)
    # int の文字列変換の桁数制限を受けずに総分数を整形する。
    return f"{Decimal(minutes):02f}:{remaining_seconds:02d}"
