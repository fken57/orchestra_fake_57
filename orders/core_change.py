"""現金会計のお釣りを計算する。"""

from .validation import integer


def change_due(total: int, tendered: int) -> int:
    """請求額と預り金を円単位で受け取り、お釣りを返す。"""
    integer(total, minimum=0)
    integer(tendered, minimum=0)
    if tendered < total:
        raise ValueError("預り金が請求額を下回っています")
    return tendered - total
