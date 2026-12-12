"""注文番号の表示形式。"""

from .validation import integer


def order_number(number: int) -> str:
    """1〜9999の注文番号を4桁の文字列で返す。"""
    return f"{integer(number, 1, 9999):04d}"
