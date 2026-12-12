"""単一明細の注文金額を受取手数料込みで計算する。"""

from orders.core_subtotal import subtotal
from orders.handler_fee import service_fee


def single_line_due(unit_price: int, quantity: int, method: str) -> int:
    """明細の小計に注文1件分の受取手数料を加え、円単位で返す。"""
    return subtotal(unit_price, quantity) + service_fee(method)
