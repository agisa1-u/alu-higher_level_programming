#!/usr/bin/python3
"""Unittest for max_integer([..])
"""
import unittest
max_integer = __import__('6-max_integer').max_integer


class TestMaxInteger(unittest.TestCase):
    """Test cases for the max_integer function."""

    def test_ordered_list(self):
        """The max is the last element of an ordered list."""
        self.assertEqual(max_integer([1, 2, 3, 4]), 4)

    def test_unordered_list(self):
        """The max is found in an unordered list."""
        self.assertEqual(max_integer([1, 3, 4, 2]), 4)

    def test_max_at_beginning(self):
        """The max is the first element."""
        self.assertEqual(max_integer([9, 2, 3, 4]), 9)

    def test_max_in_the_middle(self):
        """The max is in the middle of the list."""
        self.assertEqual(max_integer([1, 2, 99, 4, 5]), 99)

    def test_max_at_end(self):
        """The max is the last element of an unordered list."""
        self.assertEqual(max_integer([4, 1, 3, 20]), 20)

    def test_empty_list(self):
        """An empty list returns None."""
        self.assertIsNone(max_integer([]))

    def test_no_argument(self):
        """The default argument is an empty list, so None is returned."""
        self.assertIsNone(max_integer())

    def test_one_element(self):
        """A list with a single element returns that element."""
        self.assertEqual(max_integer([7]), 7)

    def test_negative_numbers(self):
        """The max of negative numbers is the closest to zero."""
        self.assertEqual(max_integer([-5, -2, -9, -1]), -1)

    def test_positive_and_negative(self):
        """Positive and negative numbers can be mixed."""
        self.assertEqual(max_integer([-10, 0, 10, -20]), 10)

    def test_all_equal(self):
        """A list of equal elements returns that element."""
        self.assertEqual(max_integer([3, 3, 3]), 3)

    def test_duplicated_max(self):
        """A max that appears several times is returned."""
        self.assertEqual(max_integer([1, 5, 2, 5, 3]), 5)

    def test_zero(self):
        """Zero can be the max."""
        self.assertEqual(max_integer([-3, 0, -1]), 0)

    def test_floats(self):
        """Floats are compared like integers."""
        self.assertEqual(max_integer([1.5, 2.5, 0.5]), 2.5)

    def test_int_and_float(self):
        """Integers and floats can be mixed."""
        self.assertEqual(max_integer([1, 2.5, 2]), 2.5)

    def test_big_numbers(self):
        """Very big integers are supported."""
        self.assertEqual(max_integer([10 ** 20, 1, 10 ** 19]), 10 ** 20)

    def test_tuple(self):
        """A tuple works like a list."""
        self.assertEqual(max_integer((1, 5, 3)), 5)

    def test_string(self):
        """A string is a sequence of comparable characters."""
        self.assertEqual(max_integer("abc"), "c")

    def test_list_not_modified(self):
        """The list is not modified by the function."""
        numbers = [3, 1, 2]
        max_integer(numbers)
        self.assertEqual(numbers, [3, 1, 2])

    def test_mixed_types(self):
        """Comparing an integer with a string raises a TypeError."""
        with self.assertRaises(TypeError):
            max_integer([1, "a", 2])

    def test_none(self):
        """None has no length, so a TypeError is raised."""
        with self.assertRaises(TypeError):
            max_integer(None)

    def test_integer_argument(self):
        """An integer is not a list, so a TypeError is raised."""
        with self.assertRaises(TypeError):
            max_integer(5)

    def test_list_of_lists(self):
        """Lists of lists are compared element by element."""
        self.assertEqual(max_integer([[1, 2], [3], [1, 5]]), [3])


if __name__ == "__main__":
    unittest.main()
