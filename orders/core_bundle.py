"""3個セットと単品の合計額を計算する。"""

from .validation import integer


def bundle_price(quantity: int) -> int:
    """数量0〜999に対し、3個セットを最大限適用した金額を円で返す。"""
    quantity = integer(quantity, 0, 999)
    bundles, singles = divmod(quantity, 3)
    return bundles * 500 + singles * 180
