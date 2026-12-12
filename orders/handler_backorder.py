"""在庫から注文数を引き当てる。"""

from .validation import integer


def allocate_stock(stock: int, quantity: int) -> tuple[int, int]:
    """引当数と不足数をこの順に返す。"""
    integer(stock, 0)
    integer(quantity, 1, 99)
    allocated = min(stock, quantity)
    return allocated, quantity - allocated
