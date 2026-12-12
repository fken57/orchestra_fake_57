"""明細の小計を円表記で表示する。"""

from orders.core_subtotal import subtotal
from orders.view_yen import format_yen


def line_total_label(unit_price: int, quantity: int) -> str:
    """単価と数量から明細の小計を計算し、円表記で返す。"""
    return format_yen(subtotal(unit_price, quantity))
