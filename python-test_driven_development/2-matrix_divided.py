#!/usr/bin/python3
"""Module for matrix_divided.

This module provides a function that divides all the elements
of a matrix (a list of lists of integers or floats) by a number.
"""


def matrix_divided(matrix, div):
    """Return a new matrix with all elements divided by div.

    Results are rounded to 2 decimal places."""
    error = "matrix must be a matrix (list of lists) of integers/floats"
    if (not isinstance(matrix, list) or matrix == [] or
            not all(isinstance(row, list) for row in matrix)):
        raise TypeError(error)
    for row in matrix:
        for element in row:
            if not isinstance(element, (int, float)):
                raise TypeError(error)
    size = len(matrix[0])
    if any(len(row) != size for row in matrix):
        raise TypeError("Each row of the matrix must have the same size")
    if not isinstance(div, (int, float)):
        raise TypeError("div must be a number")
    if div == 0:
        raise ZeroDivisionError("division by zero")
    return [[round(element / div, 2) for element in row] for row in matrix]
