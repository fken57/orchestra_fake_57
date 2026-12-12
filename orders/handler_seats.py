"""来客を案内するために必要な卓数を計算する。"""

from .validation import integer


def tables_needed(guests: int, seats_per_table: int) -> int:
    """1組全員が座れる最少の卓数を返す。"""
    guests = integer(guests, minimum=0)
    seats_per_table = integer(seats_per_table, minimum=1, maximum=12)
    return (guests + seats_per_table - 1) // seats_per_table
