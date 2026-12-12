"""注文のキャンセル可否を判定する。"""


def can_cancel(status: str) -> bool:
    """注文状態が受付済みまたは待機中なら True を返す。"""
    if not isinstance(status, str):
        raise TypeError("注文状態は文字列で指定してください")
    if status in ("received", "queued"):
        return True
    if status in ("cooking", "ready", "completed"):
        return False
    raise ValueError("不明な注文状態です")
