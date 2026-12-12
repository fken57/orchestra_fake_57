"""営業日内の経過分を時刻に変換する。"""

from .validation import integer


def format_clock(minute: int) -> str:
    """午前0時からの経過分を24時間表記の HH:MM に変換する。"""
    hour, minute_of_hour = divmod(integer(minute, 0, 1439), 60)
    return f"{hour:02d}:{minute_of_hour:02d}"
