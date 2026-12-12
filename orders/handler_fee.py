"""受取方法ごとの手数料を判定する。"""


def service_fee(method: str) -> int:
    if not isinstance(method, str):
        raise TypeError("受取方法は文字列で指定してください")
    if method == "pickup":
        return 0
    if method == "delivery":
        return 350
    raise ValueError("不明な受取方法です")
