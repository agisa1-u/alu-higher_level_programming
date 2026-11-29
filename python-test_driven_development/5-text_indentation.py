#!/usr/bin/python3
"""Module for text_indentation.

This module provides a function that prints a text with
2 new lines after each of the characters '.', '?' and ':'.
"""


def text_indentation(text):
    """Print text with 2 new lines after each '.', '?' and ':'.

    No space is left at the beginning or the end of a printed line."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    line = ""
    for char in text:
        line += char
        if char in ".?:":
            print(line.strip(" "), end="\n\n")
            line = ""
    print(line.strip(" "), end="")
