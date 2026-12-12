"""受取番号の入力を検証する。"""

import re

from .validation import integer


def parse_pickup(code: str) -> int:
    if not isinstance(code, str):
        raise TypeError("受取番号は文字列で指定してください")
    match = re.fullmatch(r"[0-9]{4}", code)
    if match is None:
        raise ValueError("受取番号は半角数字4桁で指定してください")
    return integer(int(match.group()), 1, 9999)
