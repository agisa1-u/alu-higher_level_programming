#!/usr/bin/python3
"""Module for add_integer.

This module provides a function that adds two integers.
Floats are cast to integers before the addition.
"""


def add_integer(a, b=98):
    """Return the addition of a and b (integers or floats).

    Floats are cast to integers first."""
    if not isinstance(a, (int, float)):
        raise TypeError("a must be an integer")
    if not isinstance(b, (int, float)):
        raise TypeError("b must be an integer")
    return int(a) + int(b)
