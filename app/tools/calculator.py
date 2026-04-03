def score_ratio(numerator: int, denominator: int) -> float:
    if denominator <= 0:
        return 0.0
    value = numerator / denominator
    return max(0.0, min(1.0, value))


def average(values: list[float]) -> float:
    if not values:
        return 0.0
    return sum(values) / len(values)
