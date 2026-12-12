"""割引後の明細と受取手数料から請求額を計算する。"""

from .core_discount import discounted_total
from .handler_fee import service_fee


def invoice(unit_price: int, quantity: int, percent: int, method: str) -> int:
    """割引後の明細金額に受取手数料を加えた請求額を円単位で返す。"""
    return discounted_total(unit_price, quantity, percent) + service_fee(method)
