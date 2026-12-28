import pytest
from grades import calculate_grade, is_passing


@pytest.mark.parametrize(
    "score, expected",
    [
        (100, "A"),
        (95, "A"),
        (90, "A"),
        (89.9, "B"),
        (89, "B"),
        (85, "B"),
        (80, "B"),
        (79.9, "C"),
        (79, "C"),
        (75, "C"),
        (70, "C"),
        (69.9, "D"),
        (69, "D"),
        (65, "D"),
        (60, "D"),
        (59.9, "F"),
        (59, "F"),
        (30, "F"),
        (0, "F"),
    ],
)
def test_calculate_grade_boundaries_and_partitions(score, expected):
    assert calculate_grade(score) == expected


@pytest.mark.parametrize("bad_score", [-1, -0.1, 100.1, 101, 150])
def test_calculate_grade_out_of_range_raises(bad_score):
    with pytest.raises(ValueError, match="Score must be between 0 and 100"):
        calculate_grade(bad_score)


@pytest.mark.parametrize("bad_type", ["90", None, True, False, [80]])
def test_calculate_grade_invalid_type_raises(bad_type):
    with pytest.raises(TypeError, match="Score must be a number"):
        calculate_grade(bad_type)


@pytest.mark.parametrize(
    "score, expected",
    [
        (100, True),
        (75, True),
        (60, True),
        (59.9, False),
        (59, False),
        (0, False),
    ],
)
def test_is_passing_boundaries(score, expected):
    assert is_passing(score) is expected


def test_is_passing_propagates_validation_errors():
    with pytest.raises(ValueError):
        is_passing(105)
    with pytest.raises(TypeError):
        is_passing(True)