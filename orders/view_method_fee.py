"""受取方法ごとの手数料を表示用に整形する。"""

from .handler_fee import service_fee
from .view_yen import format_yen


def fee_label(method: str) -> str:
    """受取方法に応じた手数料の表示文字列を返す。"""
    fee = service_fee(method)
    if fee == 0:
        return "手数料無料"
    return f"手数料 {format_yen(fee)}"
