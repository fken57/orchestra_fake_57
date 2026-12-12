"""量り売りの代金計算。"""

from orders.validation import integer


def weighed_price(per_100g: int, grams: int) -> int:
    """100g単価と重量から代金を求め、1円未満を切り捨てる。"""
    integer(per_100g, minimum=0)
    integer(grams, minimum=0)
    return per_100g * grams // 100
