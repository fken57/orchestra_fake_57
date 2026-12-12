"""金額を円表記に整形する。"""

from .validation import integer


def format_yen(amount: int) -> str:
    """非負整数を3桁ごとに区切り、末尾に円を付ける。"""
    return f"{integer(amount, minimum=0):,}円"
