"""返品後に残る購入金額を計算する。"""

from .validation import integer


def retained_total(unit_price: int, bought: int, returned: int) -> int:
    """購入数から返品数を引き、残った個数分の金額を円で返す。"""
    integer(unit_price, 0)
    integer(bought, 1, 99)
    integer(returned, 0, bought)
    return unit_price * (bought - returned)
