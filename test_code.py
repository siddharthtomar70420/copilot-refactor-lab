import pytest
from main import bubble_sort, sum_of_squares


def test_sort_normal():
    assert bubble_sort([5, 3, 1, 4, 2]) == [1, 2, 3, 4, 5]


def test_sort_empty():
    assert bubble_sort([]) == []


def test_sort_single():
    assert bubble_sort([1]) == [1]


def test_sort_duplicates():
    assert bubble_sort([3, 1, 3, 2]) == [1, 2, 3, 3]


def test_sort_negative():
    assert bubble_sort([-1, -5, 3]) == [-5, -1, 3]


def test_sort_already_sorted():
    assert bubble_sort([1, 2, 3]) == [1, 2, 3]


def test_sort_does_not_modify_input():
    values = [3, 1, 2]
    bubble_sort(values)
    assert values == [3, 1, 2]


def test_sum_normal():
    assert sum_of_squares([1, 2, 3]) == 14


def test_sum_empty():
    assert sum_of_squares([]) == 0


def test_sum_negative():
    assert sum_of_squares([-2, 3]) == 13


def test_sum_zero():
    assert sum_of_squares([0]) == 0
