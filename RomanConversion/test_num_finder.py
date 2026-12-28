import pytest
from num_finder import NumFinder


def test_mixed_list_finds_smallest_and_largest():
    finder = NumFinder()
    finder.find([4, 25, 7, 9])
    assert finder.smallest == 4
    assert finder.largest == 25


def test_descending_list_avoids_elif_bug():
    finder = NumFinder()
    finder.find([4, 3, 2, 1])
    assert finder.smallest == 1
    assert finder.largest == 4


def test_single_element_list():
    finder = NumFinder()
    finder.find([10])
    assert finder.smallest == 10
    assert finder.largest == 10


def test_negative_numbers():
    finder = NumFinder()
    finder.find([-10, -2, -50, -1])
    assert finder.smallest == -50
    assert finder.largest == -1


def test_empty_list_raises_value_error():
    finder = NumFinder()
    with pytest.raises(ValueError):
        finder.find([])