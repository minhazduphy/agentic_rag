from app.tools.calculator import average, score_ratio


def test_score_ratio_bounds() -> None:
    assert score_ratio(5, 4) == 1.0
    assert score_ratio(1, 4) == 0.25


def test_average() -> None:
    assert average([1, 2, 3]) == 2
