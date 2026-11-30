#!/usr/bin/python3
"""Unittests for the Square class (models/square.py)."""
import io
import json
import os
import unittest
from contextlib import redirect_stdout
from models.base import Base
from models.rectangle import Rectangle
from models.square import Square

BAD_TYPES = ["2", 1.5, None, [1], {}, (1,), {1}, True, False, float("nan")]


def capture(func):
    """Return what func prints in stdout."""
    buffer = io.StringIO()
    with redirect_stdout(buffer):
        func()
    return buffer.getvalue()


class TestSquare(unittest.TestCase):
    """Test cases for the Square class."""

    def setUp(self):
        """Reset the id counter and remove the JSON file."""
        Base._Base__nb_objects = 0
        self.remove_file()

    def tearDown(self):
        """Remove the JSON file created by the tests."""
        self.remove_file()

    @staticmethod
    def remove_file():
        """Remove Square.json if it exists."""
        if os.path.exists("Square.json"):
            os.remove("Square.json")

    @staticmethod
    def read_file():
        """Return the content of Square.json."""
        with open("Square.json", "r", encoding="utf-8") as f:
            return f.read()

    # ---- documentation ----
    def test_docstrings(self):
        """The module, the class and its methods are documented."""
        import models.square
        self.assertTrue(len(models.square.__doc__) > 0)
        self.assertTrue(len(Square.__doc__) > 0)
        for name in ("__init__", "__str__", "update", "to_dictionary"):
            with self.subTest(method=name):
                self.assertTrue(len(getattr(Square, name).__doc__) > 0)
        self.assertTrue(len(Square.size.__doc__) > 0)
        self.assertTrue(len(Square.size.fset.__doc__) > 0)

    # ---- inheritance and __init__ ----
    def test_is_a_rectangle(self):
        """Square inherits from Rectangle and Base."""
        self.assertTrue(issubclass(Square, Rectangle))
        self.assertTrue(issubclass(Square, Base))
        self.assertIsInstance(Square(1), Rectangle)

    def test_ids(self):
        """The ids come from the Base class."""
        self.assertEqual(Square(5).id, 1)
        self.assertEqual(Square(2, 2).id, 2)
        self.assertEqual(Square(3, 1, 3).id, 3)
        self.assertEqual(Square(1, 0, 0, 12).id, 12)

    def test_default_values(self):
        """x and y are 0 by default."""
        s = Square(5)
        self.assertEqual((s.size, s.x, s.y), (5, 0, 0))

    def test_all_values(self):
        """All the values are assigned."""
        s = Square(1, 2, 3, 4)
        self.assertEqual((s.size, s.x, s.y, s.id), (1, 2, 3, 4))

    def test_keyword_arguments(self):
        """Keyword arguments can be used."""
        s = Square(id=4, y=3, x=2, size=1)
        self.assertEqual((s.size, s.x, s.y, s.id), (1, 2, 3, 4))

    def test_width_and_height_equal_size(self):
        """width and height are the size."""
        s = Square(7)
        self.assertEqual((s.width, s.height), (7, 7))

    def test_no_new_attributes(self):
        """The attributes are the ones of Rectangle."""
        self.assertEqual(sorted(Square(1, 2, 3, 4).__dict__),
                         ["_Rectangle__height", "_Rectangle__width",
                          "_Rectangle__x", "_Rectangle__y", "id"])

    def test_missing_arguments(self):
        """size is mandatory."""
        with self.assertRaises(TypeError):
            Square()

    def test_too_many_arguments(self):
        """Five arguments are too many."""
        with self.assertRaises(TypeError):
            Square(1, 2, 3, 4, 5)

    # ---- validation (inherited from Rectangle) ----
    def test_size_type(self):
        """size must be an integer (error of the width)."""
        for value in BAD_TYPES:
            with self.subTest(value=value):
                with self.assertRaisesRegex(
                        TypeError, "^width must be an integer$"):
                    Square(value)

    def test_size_value(self):
        """size must be > 0 (error of the width)."""
        for value in (0, -1, -100):
            with self.subTest(value=value):
                with self.assertRaisesRegex(
                        ValueError, "^width must be > 0$"):
                    Square(value)

    def test_x_type(self):
        """x must be an integer."""
        for value in BAD_TYPES:
            with self.subTest(value=value):
                with self.assertRaisesRegex(
                        TypeError, "^x must be an integer$"):
                    Square(1, value)

    def test_y_type(self):
        """y must be an integer."""
        for value in BAD_TYPES:
            with self.subTest(value=value):
                with self.assertRaisesRegex(
                        TypeError, "^y must be an integer$"):
                    Square(1, 2, value)

    def test_x_value(self):
        """x must be >= 0."""
        with self.assertRaisesRegex(ValueError, "^x must be >= 0$"):
            Square(1, -1)

    def test_y_value(self):
        """y must be >= 0."""
        with self.assertRaisesRegex(ValueError, "^y must be >= 0$"):
            Square(1, 2, -1)

    def test_x_y_setters(self):
        """The setters of x and y are inherited."""
        s = Square(1)
        s.x = 5
        s.y = 6
        self.assertEqual((s.x, s.y), (5, 6))
        with self.assertRaises(ValueError):
            s.x = -1
        with self.assertRaises(TypeError):
            s.y = "6"

    # ---- area, display, __str__ ----
    def test_area(self):
        """The area is size * size."""
        self.assertEqual(Square(5).area(), 25)
        self.assertEqual(Square(2, 2).area(), 4)
        self.assertEqual(Square(3, 1, 3).area(), 9)

    def test_display(self):
        """display prints the square (task example)."""
        self.assertEqual(capture(Square(5).display), "#####\n" * 5)
        self.assertEqual(capture(Square(2, 2).display), "  ##\n  ##\n")
        self.assertEqual(capture(Square(3, 1, 3).display),
                         "\n\n\n ###\n ###\n ###\n")

    def test_str(self):
        """The string representation (task example)."""
        self.assertEqual(str(Square(5)), "[Square] (1) 0/0 - 5")
        self.assertEqual(str(Square(2, 2)), "[Square] (2) 2/0 - 2")
        self.assertEqual(str(Square(3, 1, 3)), "[Square] (3) 1/3 - 3")
        self.assertEqual(str(Square(4, 5, 6, 7)), "[Square] (7) 5/6 - 4")

    def test_print(self):
        """print uses __str__."""
        self.assertEqual(capture(lambda: print(Square(1, 2, 3, 4))),
                         "[Square] (4) 2/3 - 1\n")

    # ---- size ----
    def test_size_getter(self):
        """The size getter returns the width."""
        self.assertEqual(Square(5).size, 5)

    def test_size_setter(self):
        """The size setter assigns the width and the height."""
        s = Square(5)
        s.size = 10
        self.assertEqual((s.size, s.width, s.height), (10, 10, 10))
        self.assertEqual(str(s), "[Square] (1) 0/0 - 10")

    def test_size_setter_type(self):
        """The error is the one of the width (task example)."""
        s = Square(5)
        with self.assertRaisesRegex(TypeError, "width must be an integer"):
            s.size = "9"
        for value in BAD_TYPES:
            with self.subTest(value=value):
                with self.assertRaises(TypeError):
                    s.size = value

    def test_size_setter_value(self):
        """The error is the one of the width."""
        s = Square(5)
        for value in (0, -1):
            with self.assertRaisesRegex(ValueError, "width must be > 0"):
                s.size = value

    def test_size_setter_keeps_old_value(self):
        """An invalid size doesn't change the square."""
        s = Square(5)
        with self.assertRaises(ValueError):
            s.size = 0
        self.assertEqual((s.width, s.height), (5, 5))

    def test_width_setter_is_inherited(self):
        """Setting the width alone is possible (inherited)."""
        s = Square(5)
        s.width = 6
        self.assertEqual((s.width, s.height), (6, 5))

    # ---- update ----
    def test_update_args(self):
        """update with no-keyword arguments (task example)."""
        s = Square(5)
        self.assertEqual(str(s), "[Square] (1) 0/0 - 5")
        s.update(10)
        self.assertEqual(str(s), "[Square] (10) 0/0 - 5")
        s.update(1, 2)
        self.assertEqual(str(s), "[Square] (1) 0/0 - 2")
        s.update(1, 2, 3)
        self.assertEqual(str(s), "[Square] (1) 3/0 - 2")
        s.update(1, 2, 3, 4)
        self.assertEqual(str(s), "[Square] (1) 3/4 - 2")

    def test_update_extra_args_ignored(self):
        """Arguments after the fourth are ignored."""
        s = Square(1)
        s.update(1, 2, 3, 4, 5, 6)
        self.assertEqual(s.to_dictionary(),
                         {"id": 1, "size": 2, "x": 3, "y": 4})

    def test_update_kwargs(self):
        """update with keyword arguments (task example)."""
        s = Square(5)
        s.update(1, 2, 3, 4)
        s.update(x=12)
        self.assertEqual(str(s), "[Square] (1) 12/4 - 2")
        s.update(size=7, y=1)
        self.assertEqual(str(s), "[Square] (1) 12/1 - 7")
        s.update(size=7, id=89, y=1)
        self.assertEqual(str(s), "[Square] (89) 12/1 - 7")

    def test_update_kwargs_skipped_if_args(self):
        """kwargs are skipped if args is not empty."""
        s = Square(1, 0, 0, 1)
        s.update(5, size=100, x=100)
        self.assertEqual(s.to_dictionary(),
                         {"id": 5, "size": 1, "x": 0, "y": 0})

    def test_update_kwargs_unknown_key(self):
        """Unknown keys are ignored."""
        s = Square(1)
        s.update(color="red", height=9)
        self.assertFalse(hasattr(s, "color"))
        self.assertEqual((s.width, s.height), (1, 1))

    def test_update_validation(self):
        """update validates the values."""
        s = Square(1)
        with self.assertRaisesRegex(TypeError, "width must be an integer"):
            s.update(1, "2")
        with self.assertRaisesRegex(ValueError, "width must be > 0"):
            s.update(1, 0)
        with self.assertRaisesRegex(ValueError, "x must be >= 0"):
            s.update(1, 2, -1)
        with self.assertRaisesRegex(TypeError, "y must be an integer"):
            s.update(1, 2, 3, "4")
        with self.assertRaisesRegex(TypeError, "width must be an integer"):
            s.update(size="2")
        with self.assertRaisesRegex(ValueError, "x must be >= 0"):
            s.update(x=-1)

    def test_update_no_arguments(self):
        """update without arguments changes nothing."""
        s = Square(1, 2, 3, 4)
        s.update()
        self.assertEqual(s.to_dictionary(),
                         {"id": 4, "size": 1, "x": 2, "y": 3})

    # ---- to_dictionary ----
    def test_to_dictionary(self):
        """The dictionary has id, size, x and y."""
        s = Square(10, 2, 1)
        self.assertEqual(s.to_dictionary(),
                         {"id": 1, "size": 10, "x": 2, "y": 1})

    def test_to_dictionary_type(self):
        """The result is a dict."""
        self.assertIs(type(Square(1).to_dictionary()), dict)

    def test_to_dictionary_with_update(self):
        """The dictionary can be given to update (task example)."""
        s1 = Square(10, 2, 1)
        s2 = Square(1, 1)
        s2.update(**s1.to_dictionary())
        self.assertEqual(str(s2), "[Square] (1) 2/1 - 10")
        self.assertFalse(s1 == s2)

    def test_to_dictionary_is_a_copy(self):
        """Changing the dictionary doesn't change the instance."""
        s = Square(1)
        d = s.to_dictionary()
        d["size"] = 99
        self.assertEqual(s.size, 1)

    # ---- JSON string methods (called on Square) ----
    def test_to_json_string_none(self):
        """Square.to_json_string(None) gives '[]'."""
        self.assertEqual(Square.to_json_string(None), "[]")

    def test_to_json_string_empty_list(self):
        """Square.to_json_string([]) gives '[]'."""
        self.assertEqual(Square.to_json_string([]), "[]")

    def test_to_json_string_one_dictionary(self):
        """Square.to_json_string with the dictionary of an instance."""
        d = Square(1).to_dictionary()
        result = Square.to_json_string([d])
        self.assertIs(type(result), str)
        self.assertEqual(json.loads(result), [d])

    def test_from_json_string_none(self):
        """Square.from_json_string(None) gives an empty list."""
        self.assertEqual(Square.from_json_string(None), [])

    def test_from_json_string_empty_string(self):
        """Square.from_json_string('') gives an empty list."""
        self.assertEqual(Square.from_json_string(""), [])

    def test_from_json_string_empty_list(self):
        """Square.from_json_string('[]') gives an empty list."""
        self.assertEqual(Square.from_json_string("[]"), [])

    def test_from_json_string_round_trip(self):
        """Square.from_json_string reads what to_json_string wrote."""
        ds = [Square(1).to_dictionary(), Square(2, 3, 4).to_dictionary()]
        result = Square.from_json_string(Square.to_json_string(ds))
        self.assertIs(type(result), list)
        self.assertEqual(result, ds)

    # ---- save_to_file (called on Square) ----
    def test_save_to_file_none(self):
        """Square.save_to_file(None) creates Square.json with '[]'."""
        Square.save_to_file(None)
        self.assertTrue(os.path.exists("Square.json"))
        self.assertEqual(self.read_file(), "[]")

    def test_save_to_file_empty_list(self):
        """Square.save_to_file([]) creates Square.json with '[]'."""
        Square.save_to_file([])
        self.assertTrue(os.path.exists("Square.json"))
        self.assertEqual(self.read_file(), "[]")

    def test_save_to_file_one_instance(self):
        """Square.save_to_file with one instance (exact content)."""
        Square.save_to_file([Square(1)])
        self.assertEqual(
            self.read_file(), '[{"id": 1, "size": 1, "x": 0, "y": 0}]')

    def test_save_to_file_many_instances(self):
        """Square.save_to_file with several instances."""
        objs = [Square(1), Square(2, 3, 4), Square(5, 6, 7, 8)]
        Square.save_to_file(objs)
        self.assertEqual(json.loads(self.read_file()),
                         [o.to_dictionary() for o in objs])
        self.assertEqual(self.read_file(),
                         Square.to_json_string(
                             [o.to_dictionary() for o in objs]))

    def test_save_to_file_overwrites_file(self):
        """Square.save_to_file overwrites the existing file."""
        Square.save_to_file([Square(1), Square(2, 3, 4)])
        Square.save_to_file([Square(1)])
        self.assertEqual(len(json.loads(self.read_file())), 1)
        Square.save_to_file(None)
        self.assertEqual(self.read_file(), "[]")
        Square.save_to_file([Square(1)])
        Square.save_to_file([])
        self.assertEqual(self.read_file(), "[]")

    def test_save_to_file_only_its_own_file(self):
        """Only Square.json is created by Square.save_to_file."""
        Square.save_to_file([Square(1)])
        self.assertEqual(sorted(f for f in os.listdir(".")
                                if f.endswith(".json")), ["Square.json"])

    # ---- load_from_file (called on Square) ----
    def test_load_from_file_when_file_does_not_exist(self):
        """Square.load_from_file() gives [] if the file doesn't exist."""
        result = Square.load_from_file()
        self.assertIs(type(result), list)
        self.assertEqual(result, [])

    def test_load_from_file_when_file_exists(self):
        """Square.load_from_file() gives the saved instances."""
        objs = [Square(1), Square(2, 3, 4), Square(5, 6, 7, 8)]
        Square.save_to_file(objs)
        result = Square.load_from_file()
        self.assertIs(type(result), list)
        self.assertEqual(len(result), len(objs))
        for loaded, original in zip(result, objs):
            self.assertIs(type(loaded), Square)
            self.assertIsNot(loaded, original)
            self.assertEqual(loaded.to_dictionary(),
                             original.to_dictionary())

    def test_load_from_file_after_none_or_empty(self):
        """Square.load_from_file() gives [] after saving None or []."""
        Square.save_to_file(None)
        self.assertEqual(Square.load_from_file(), [])
        Square.save_to_file([])
        self.assertEqual(Square.load_from_file(), [])

    def test_load_from_file_keeps_the_order(self):
        """The loaded instances are in the saved order."""
        objs = [Square(1, 0, 0, n) for n in (30, 10, 20)]
        Square.save_to_file(objs)
        self.assertEqual([o.id for o in Square.load_from_file()],
                         [30, 10, 20])

    def test_load_from_file_one_instance(self):
        """Square.load_from_file() with a single instance."""
        original = Square(1)
        Square.save_to_file([original])
        result = Square.load_from_file()
        self.assertEqual(len(result), 1)
        self.assertEqual(str(result[0]), str(original))

    # ---- create (called on Square) ----
    def test_create_all_attributes(self):
        """Square.create sets all the attributes."""
        obj = Square.create(id=5, size=3, x=1, y=2)
        self.assertIs(type(obj), Square)
        self.assertEqual((obj.id, obj.size, obj.x, obj.y),
                         (5, 3, 1, 2))

    def test_create_from_to_dictionary(self):
        """Square.create rebuilds an equivalent instance."""
        original = Square(4, 1, 2, 9)
        copy = Square.create(**original.to_dictionary())
        self.assertIsNot(copy, original)
        self.assertEqual(copy.to_dictionary(), original.to_dictionary())


if __name__ == "__main__":
    unittest.main()
