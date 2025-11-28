import math
from typing import List


def geometric_mean(values: List[float]) -> float:
    if not values:
        return 0
    product = 1
    for v in values:
        product *= v
    return product ** (1 / len(values))
