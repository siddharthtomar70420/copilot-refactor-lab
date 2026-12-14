import pytest
from main import bubble_sort, sum_of_squares

def test_bubble_sort():
    assert bubble_sort([5, 3, 1, 4, 2]) == [1, 2, 3, 4, 5]

def test_empty():
    assert bubble_sort([]) == []

def test_duplicates():
    assert bubble_sort([3, 1, 3]) == [1, 3, 3]

def test_sum_of_squares():
    assert sum_of_squares([1, 2, 3]) == 14

def test_sum_empty():
    assert sum_of_squares([]) == 0
