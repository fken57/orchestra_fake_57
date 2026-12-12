"""円単位の合計を人数で均等に割る。"""

from orders.validation import integer


def split_bill(total: int, people: int) -> list[int]:
    """余った円を先頭から一人につき1円ずつ配る。"""
    integer(total, 0)
    integer(people, 1, 20)

    share, remainder = divmod(total, people)
    return [share + 1] * remainder + [share] * (people - remainder)
