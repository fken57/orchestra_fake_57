"""公開関数で使う整数の検証。"""


def integer(value: int, minimum: int, maximum: int | None = None) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError("整数を指定してください")
    if value < minimum or (maximum is not None and value > maximum):
        raise ValueError("許容範囲外です")
    return value
