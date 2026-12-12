"""受付済み件数の進捗率を表示する。"""

from orders.validation import integer


def progress_label(done: int, total: int) -> str:
    """完了率を整数パーセントに切り捨てて返す。"""
    total = integer(total, minimum=1)
    done = integer(done, minimum=0, maximum=total)
    return f"{done * 100 // total}%"
