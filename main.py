"""Optimized Python utility functions."""

def bubble_sort(numbers):
    """
    Sort numbers in ascending order using optimized bubble sort.

    Args:
        numbers: List of comparable numbers.

    Returns:
        A new sorted list.
    """
    # Refactored bubble sort for better efficiency.
    arr = list(numbers)
    n = len(arr)

    for i in range(n):
        swapped = False

        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        if not swapped:
            break

    return arr


def sum_of_squares(numbers):
    """
    Calculate the sum of squares of numbers.

    Args:
        numbers: Iterable of numeric values.

    Returns:
        Sum of squared values.
    """
    # Simplified using Python generator expression.
    return sum(x ** 2 for x in numbers)
