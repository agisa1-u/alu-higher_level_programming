#!/usr/bin/python3
"""Unittests for the Rectangle class (models/rectangle.py)."""
import io
import json
import os
import unittest
from contextlib import redirect_stdout
from models.base import Base
from models.rectangle import Rectangle

BAD_TYPES = ["2", 1.5, None, [1], {}, (1,), {1}, True, False, float("nan")]


def capture(func):
    """Return what func prints in stdout."""
    buffer = io.StringIO()
    with redirect_stdout(buffer):
        func()
    return buffer.getvalue()


class TestRectangle(unittest.TestCase):
    """Test cases for the Rectangle class."""

    def setUp(self):
        """Reset the id counter and remove the JSON file."""
        Base._Base__nb_objects = 0
        self.remove_file()

    def tearDown(self):
        """Remove the JSON file created by the tests."""
        self.remove_file()

    @staticmethod
    def remove_file():
        """Remove Rectangle.json if it exists."""
        if os.path.exists("Rectangle.json"):
            os.remove("Rectangle.json")

    @staticmethod
    def read_file():
        """Return the content of Rectangle.json."""
        with open("Rectangle.json", "r", encoding="utf-8") as f:
            return f.read()

    # ---- documentation ----
    def test_docstrings(self):
        """The module, the class and its methods are documented."""
        import models.rectangle
        self.assertTrue(len(models.rectangle.__doc__) > 0)
        self.assertTrue(len(Rectangle.__doc__) > 0)
        for name in ("__init__", "_check_integer", "area", "display",
                     "__str__", "update", "to_dictionary"):
            with self.subTest(method=name):
                self.assertTrue(len(getattr(Rectangle, name).__doc__) > 0)
        for name in ("width", "height", "x", "y"):
            with self.subTest(property=name):
                self.assertTrue(len(getattr(Rectangle, name).__doc__) > 0)
                self.assertTrue(len(getattr(Rectangle, name).fset.__doc__) > 0)

    # ---- inheritance and __init__ ----
    def test_is_a_base(self):
        """Rectangle inherits from Base."""
        self.assertTrue(issubclass(Rectangle, Base))
        self.assertIsInstance(Rectangle(1, 1), Base)

    def test_ids(self):
        """The ids come from the Base class (task example)."""
        self.assertEqual(Rectangle(10, 2).id, 1)
        self.assertEqual(Rectangle(2, 10).id, 2)
        self.assertEqual(Rectangle(10, 2, 0, 0, 12).id, 12)

    def test_ids_are_shared_with_base(self):
        """Base and Rectangle share the same counter."""
        self.assertEqual(Base().id, 1)
        self.assertEqual(Rectangle(1, 1).id, 2)

    def test_default_values(self):
        """x and y are 0 by default."""
        r = Rectangle(3, 4)
        self.assertEqual((r.width, r.height, r.x, r.y), (3, 4, 0, 0))

    def test_all_values(self):
        """All the values are assigned."""
        r = Rectangle(1, 2, 3, 4, 5)
        self.assertEqual((r.width, r.height, r.x, r.y, r.id), (1, 2, 3, 4, 5))

    def test_keyword_arguments(self):
        """Keyword arguments can be used."""
        r = Rectangle(height=2, width=1, y=4, x=3, id=5)
        self.assertEqual((r.width, r.height, r.x, r.y, r.id), (1, 2, 3, 4, 5))

    def test_private_attributes(self):
        """The attributes are private."""
        r = Rectangle(1, 2, 3, 4, 5)
        self.assertEqual(r.__dict__, {"id": 5, "_Rectangle__width": 1,
                                      "_Rectangle__height": 2,
                                      "_Rectangle__x": 3,
                                      "_Rectangle__y": 4})

    def test_missing_arguments(self):
        """width and height are mandatory."""
        with self.assertRaises(TypeError):
            Rectangle()
        with self.assertRaises(TypeError):
            Rectangle(1)

    def test_too_many_arguments(self):
        """Six arguments are too many."""
        with self.assertRaises(TypeError):
            Rectangle(1, 2, 3, 4, 5, 6)

    # ---- getters and setters ----
    def test_setters(self):
        """The setters change the values."""
        r = Rectangle(1, 1)
        r.width = 10
        r.height = 20
        r.x = 30
        r.y = 40
        self.assertEqual((r.width, r.height, r.x, r.y), (10, 20, 30, 40))

    def test_setters_accept_limits(self):
        """1 is the lowest width and height, 0 the lowest x and y."""
        r = Rectangle(1, 1, 0, 0)
        r.width = 1
        r.height = 1
        r.x = 0
        r.y = 0
        self.assertEqual((r.width, r.height, r.x, r.y), (1, 1, 0, 0))

    def test_big_values(self):
        """Very big integers are accepted."""
        r = Rectangle(10 ** 20, 10 ** 21, 10 ** 22, 10 ** 23)
        self.assertEqual(r.width, 10 ** 20)
        self.assertEqual(r.y, 10 ** 23)

    # ---- validation: type ----
    def test_width_type(self):
        """width must be an integer."""
        for value in BAD_TYPES:
            with self.subTest(value=value):
                with self.assertRaisesRegex(
                        TypeError, "^width must be an integer$"):
                    Rectangle(value, 2)
                r = Rectangle(1, 2)
                with self.assertRaisesRegex(
                        TypeError, "^width must be an integer$"):
                    r.width = value

    def test_height_type(self):
        """height must be an integer."""
        for value in BAD_TYPES:
            with self.subTest(value=value):
                with self.assertRaisesRegex(
                        TypeError, "^height must be an integer$"):
                    Rectangle(1, value)
                r = Rectangle(1, 2)
                with self.assertRaisesRegex(
                        TypeError, "^height must be an integer$"):
                    r.height = value

    def test_x_type(self):
        """x must be an integer."""
        for value in BAD_TYPES:
            with self.subTest(value=value):
                with self.assertRaisesRegex(
                        TypeError, "^x must be an integer$"):
                    Rectangle(1, 2, value)
                r = Rectangle(1, 2)
                with self.assertRaisesRegex(
                        TypeError, "^x must be an integer$"):
                    r.x = value

    def test_y_type(self):
        """y must be an integer."""
        for value in BAD_TYPES:
            with self.subTest(value=value):
                with self.assertRaisesRegex(
                        TypeError, "^y must be an integer$"):
                    Rectangle(1, 2, 3, value)
                r = Rectangle(1, 2)
                with self.assertRaisesRegex(
                        TypeError, "^y must be an integer$"):
                    r.y = value

    # ---- validation: value ----
    def test_width_value(self):
        """width must be > 0."""
        for value in (0, -1, -100):
            with self.subTest(value=value):
                with self.assertRaisesRegex(
                        ValueError, "^width must be > 0$"):
                    Rectangle(value, 2)
                r = Rectangle(1, 2)
                with self.assertRaisesRegex(
                        ValueError, "^width must be > 0$"):
                    r.width = value

    def test_height_value(self):
        """height must be > 0."""
        for value in (0, -1, -100):
            with self.subTest(value=value):
                with self.assertRaisesRegex(
                        ValueError, "^height must be > 0$"):
                    Rectangle(1, value)
                r = Rectangle(1, 2)
                with self.assertRaisesRegex(
                        ValueError, "^height must be > 0$"):
                    r.height = value

    def test_x_value(self):
        """x must be >= 0."""
        for value in (-1, -100):
            with self.subTest(value=value):
                with self.assertRaisesRegex(
                        ValueError, "^x must be >= 0$"):
                    Rectangle(1, 2, value)
                r = Rectangle(1, 2)
                with self.assertRaisesRegex(
                        ValueError, "^x must be >= 0$"):
                    r.x = value

    def test_y_value(self):
        """y must be >= 0."""
        for value in (-1, -100):
            with self.subTest(value=value):
                with self.assertRaisesRegex(
                        ValueError, "^y must be >= 0$"):
                    Rectangle(1, 2, 3, value)
                r = Rectangle(1, 2)
                with self.assertRaisesRegex(
                        ValueError, "^y must be >= 0$"):
                    r.y = value

    def test_failed_setter_keeps_old_value(self):
        """An invalid value doesn't change the attribute."""
        r = Rectangle(5, 6, 7, 8)
        for name in ("width", "height", "x", "y"):
            with self.assertRaises((TypeError, ValueError)):
                setattr(r, name, -1 if name in ("x", "y") else 0)
        self.assertEqual((r.width, r.height, r.x, r.y), (5, 6, 7, 8))

    def test_validation_order(self):
        """Attributes are validated in this order: width, height, x, y."""
        with self.assertRaisesRegex(TypeError, "width"):
            Rectangle("a", "b", "c", "d")
        with self.assertRaisesRegex(TypeError, "height"):
            Rectangle(1, "b", "c", "d")
        with self.assertRaisesRegex(TypeError, "x"):
            Rectangle(1, 1, "c", "d")
        with self.assertRaisesRegex(TypeError, "y"):
            Rectangle(1, 1, 1, "d")

    def test_type_is_checked_before_value(self):
        """A wrong type is reported before a wrong value."""
        with self.assertRaises(TypeError):
            Rectangle(-1.5, 2)

    def test_task_examples(self):
        """The error messages of the task examples."""
        with self.assertRaisesRegex(TypeError, "height must be an integer"):
            Rectangle(10, "2")
        r = Rectangle(10, 2)
        with self.assertRaisesRegex(ValueError, "width must be > 0"):
            r.width = -10
        with self.assertRaisesRegex(TypeError, "x must be an integer"):
            r.x = {}
        with self.assertRaisesRegex(ValueError, "y must be >= 0"):
            Rectangle(10, 2, 3, -1)

    # ---- area ----
    def test_area(self):
        """The area is width * height (task example)."""
        self.assertEqual(Rectangle(3, 2).area(), 6)
        self.assertEqual(Rectangle(2, 10).area(), 20)
        self.assertEqual(Rectangle(8, 7, 0, 0, 12).area(), 56)

    def test_area_one(self):
        """The smallest area is 1."""
        self.assertEqual(Rectangle(1, 1).area(), 1)

    def test_area_big(self):
        """A very big area."""
        self.assertEqual(Rectangle(10 ** 10, 10 ** 10).area(), 10 ** 20)

    def test_area_after_change(self):
        """The area follows the attributes."""
        r = Rectangle(2, 3)
        r.width = 5
        self.assertEqual(r.area(), 15)

    def test_area_too_many_arguments(self):
        """No argument is expected."""
        with self.assertRaises(TypeError):
            Rectangle(1, 1).area(1)

    # ---- display ----
    def test_display(self):
        """display prints the rectangle with #."""
        self.assertEqual(capture(Rectangle(4, 6).display),
                         "####\n" * 6)
        self.assertEqual(capture(Rectangle(2, 2).display), "##\n##\n")

    def test_display_one(self):
        """The smallest rectangle."""
        self.assertEqual(capture(Rectangle(1, 1).display), "#\n")

    def test_display_x_y(self):
        """x and y are used (task example)."""
        self.assertEqual(capture(Rectangle(2, 3, 2, 2).display),
                         "\n\n  ##\n  ##\n  ##\n")
        self.assertEqual(capture(Rectangle(3, 2, 1, 0).display),
                         " ###\n ###\n")

    def test_display_only_y(self):
        """Only y: blank lines before the rectangle."""
        self.assertEqual(capture(Rectangle(1, 1, 0, 3).display), "\n\n\n#\n")

    def test_display_no_trailing_spaces(self):
        """Lines are not filled with spaces after the #."""
        for line in capture(Rectangle(2, 2, 3, 0).display).splitlines():
            self.assertEqual(line, "   ##")

    def test_display_returns_none(self):
        """display prints and returns None."""
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            result = Rectangle(1, 1).display()
        self.assertIsNone(result)

    def test_display_too_many_arguments(self):
        """No argument is expected."""
        with self.assertRaises(TypeError):
            Rectangle(1, 1).display(1)

    # ---- __str__ ----
    def test_str(self):
        """The string representation (task example)."""
        self.assertEqual(str(Rectangle(4, 6, 2, 1, 12)),
                         "[Rectangle] (12) 2/1 - 4/6")
        self.assertEqual(str(Rectangle(5, 5, 1)),
                         "[Rectangle] (1) 1/0 - 5/5")

    def test_print(self):
        """print uses __str__."""
        self.assertEqual(capture(lambda: print(Rectangle(1, 2, 3, 4, 5))),
                         "[Rectangle] (5) 3/4 - 1/2\n")

    def test_str_after_change(self):
        """__str__ follows the attributes."""
        r = Rectangle(1, 2, 3, 4, 5)
        r.width = 10
        self.assertEqual(str(r), "[Rectangle] (5) 3/4 - 10/2")

    # ---- update with *args ----
    def test_update_args(self):
        """update with no-keyword arguments (task example)."""
        r = Rectangle(10, 10, 10, 10)
        self.assertEqual(str(r), "[Rectangle] (1) 10/10 - 10/10")
        r.update(89)
        self.assertEqual(str(r), "[Rectangle] (89) 10/10 - 10/10")
        r.update(89, 2)
        self.assertEqual(str(r), "[Rectangle] (89) 10/10 - 2/10")
        r.update(89, 2, 3)
        self.assertEqual(str(r), "[Rectangle] (89) 10/10 - 2/3")
        r.update(89, 2, 3, 4)
        self.assertEqual(str(r), "[Rectangle] (89) 4/10 - 2/3")
        r.update(89, 2, 3, 4, 5)
        self.assertEqual(str(r), "[Rectangle] (89) 4/5 - 2/3")

    def test_update_extra_args_ignored(self):
        """Arguments after the fifth are ignored."""
        r = Rectangle(1, 1)
        r.update(1, 2, 3, 4, 5, 6, 7)
        self.assertEqual((r.id, r.width, r.height, r.x, r.y), (1, 2, 3, 4, 5))

    def test_update_args_validation(self):
        """update validates the values."""
        r = Rectangle(1, 1)
        with self.assertRaisesRegex(TypeError, "width must be an integer"):
            r.update(1, "2")
        with self.assertRaisesRegex(ValueError, "height must be > 0"):
            r.update(1, 2, 0)
        with self.assertRaisesRegex(ValueError, "x must be >= 0"):
            r.update(1, 2, 3, -1)
        with self.assertRaisesRegex(TypeError, "y must be an integer"):
            r.update(1, 2, 3, 4, None)

    def test_update_args_set_id_none(self):
        """The id can be updated with any value."""
        r = Rectangle(1, 1)
        r.update(None)
        self.assertIsNone(r.id)

    def test_update_no_arguments(self):
        """update without arguments changes nothing."""
        r = Rectangle(1, 2, 3, 4, 5)
        r.update()
        self.assertEqual(r.to_dictionary(),
                         {"id": 5, "width": 1, "height": 2, "x": 3, "y": 4})

    # ---- update with **kwargs ----
    def test_update_kwargs(self):
        """update with keyword arguments (task example)."""
        r = Rectangle(10, 10, 10, 10)
        r.update(height=1)
        self.assertEqual(str(r), "[Rectangle] (1) 10/10 - 10/1")
        r.update(width=1, x=2)
        self.assertEqual(str(r), "[Rectangle] (1) 2/10 - 1/1")
        r.update(y=1, width=2, x=3, id=89)
        self.assertEqual(str(r), "[Rectangle] (89) 3/1 - 2/1")
        r.update(x=1, height=2, y=3, width=4)
        self.assertEqual(str(r), "[Rectangle] (89) 1/3 - 4/2")

    def test_update_kwargs_skipped_if_args(self):
        """kwargs are skipped if args is not empty."""
        r = Rectangle(1, 1, 0, 0, 1)
        r.update(5, width=100, height=100)
        self.assertEqual(r.to_dictionary(),
                         {"id": 5, "width": 1, "height": 1, "x": 0, "y": 0})

    def test_update_kwargs_unknown_key(self):
        """Unknown keys are ignored."""
        r = Rectangle(1, 1)
        r.update(color="red", size=3)
        self.assertFalse(hasattr(r, "color"))
        self.assertFalse(hasattr(r, "size"))

    def test_update_kwargs_validation(self):
        """update validates the values."""
        r = Rectangle(1, 1)
        with self.assertRaisesRegex(TypeError, "width must be an integer"):
            r.update(width="2")
        with self.assertRaisesRegex(ValueError, "height must be > 0"):
            r.update(height=0)
        with self.assertRaisesRegex(ValueError, "x must be >= 0"):
            r.update(x=-1)
        with self.assertRaisesRegex(TypeError, "y must be an integer"):
            r.update(y=1.5)

    def test_update_returns_none(self):
        """update returns None."""
        self.assertIsNone(Rectangle(1, 1).update(1, 2))

    # ---- to_dictionary ----
    def test_to_dictionary(self):
        """The dictionary has id, width, height, x and y."""
        r = Rectangle(10, 2, 1, 9)
        self.assertEqual(r.to_dictionary(),
                         {"id": 1, "width": 10, "height": 2, "x": 1, "y": 9})

    def test_to_dictionary_type(self):
        """The result is a dict."""
        self.assertIs(type(Rectangle(1, 1).to_dictionary()), dict)

    def test_to_dictionary_is_a_copy(self):
        """Changing the dictionary doesn't change the instance."""
        r = Rectangle(1, 1)
        d = r.to_dictionary()
        d["width"] = 99
        self.assertEqual(r.width, 1)

    def test_to_dictionary_with_update(self):
        """The dictionary can be given to update (task example)."""
        r1 = Rectangle(10, 2, 1, 9)
        r2 = Rectangle(1, 1)
        r2.update(**r1.to_dictionary())
        self.assertEqual(str(r2), "[Rectangle] (1) 1/9 - 10/2")
        self.assertFalse(r1 == r2)
        self.assertIsNot(r1, r2)

    def test_to_dictionary_too_many_arguments(self):
        """No argument is expected."""
        with self.assertRaises(TypeError):
            Rectangle(1, 1).to_dictionary(1)

    # ---- JSON string methods (called on Rectangle) ----
    def test_to_json_string_none(self):
        """Rectangle.to_json_string(None) gives '[]'."""
        self.assertEqual(Rectangle.to_json_string(None), "[]")

    def test_to_json_string_empty_list(self):
        """Rectangle.to_json_string([]) gives '[]'."""
        self.assertEqual(Rectangle.to_json_string([]), "[]")

    def test_to_json_string_one_dictionary(self):
        """Rectangle.to_json_string with the dictionary of an instance."""
        d = Rectangle(1, 2).to_dictionary()
        result = Rectangle.to_json_string([d])
        self.assertIs(type(result), str)
        self.assertEqual(json.loads(result), [d])

    def test_from_json_string_none(self):
        """Rectangle.from_json_string(None) gives an empty list."""
        self.assertEqual(Rectangle.from_json_string(None), [])

    def test_from_json_string_empty_string(self):
        """Rectangle.from_json_string('') gives an empty list."""
        self.assertEqual(Rectangle.from_json_string(""), [])

    def test_from_json_string_empty_list(self):
        """Rectangle.from_json_string('[]') gives an empty list."""
        self.assertEqual(Rectangle.from_json_string("[]"), [])

    def test_from_json_string_round_trip(self):
        """Rectangle.from_json_string reads what to_json_string wrote."""
        ds = [Rectangle(1, 2).to_dictionary(),
              Rectangle(3, 4, 5, 6).to_dictionary()]
        result = Rectangle.from_json_string(Rectangle.to_json_string(ds))
        self.assertIs(type(result), list)
        self.assertEqual(result, ds)

    # ---- save_to_file (called on Rectangle) ----
    def test_save_to_file_none(self):
        """Rectangle.save_to_file(None) creates Rectangle.json with '[]'."""
        Rectangle.save_to_file(None)
        self.assertTrue(os.path.exists("Rectangle.json"))
        self.assertEqual(self.read_file(), "[]")

    def test_save_to_file_empty_list(self):
        """Rectangle.save_to_file([]) creates Rectangle.json with '[]'."""
        Rectangle.save_to_file([])
        self.assertTrue(os.path.exists("Rectangle.json"))
        self.assertEqual(self.read_file(), "[]")

    def test_save_to_file_one_instance(self):
        """Rectangle.save_to_file with one instance (exact content)."""
        Rectangle.save_to_file([Rectangle(1, 2)])
        self.assertEqual(
            self.read_file(),
            '[{"id": 1, "width": 1, "height": 2, "x": 0, "y": 0}]')

    def test_save_to_file_many_instances(self):
        """Rectangle.save_to_file with several instances."""
        objs = [Rectangle(1, 2), Rectangle(3, 4, 5, 6), Rectangle(7, 8, 9, 1)]
        Rectangle.save_to_file(objs)
        self.assertEqual(json.loads(self.read_file()),
                         [o.to_dictionary() for o in objs])
        self.assertEqual(self.read_file(),
                         Rectangle.to_json_string(
                             [o.to_dictionary() for o in objs]))

    def test_save_to_file_overwrites_file(self):
        """Rectangle.save_to_file overwrites the existing file."""
        Rectangle.save_to_file([Rectangle(1, 2), Rectangle(3, 4, 5, 6)])
        Rectangle.save_to_file([Rectangle(1, 1)])
        self.assertEqual(len(json.loads(self.read_file())), 1)
        Rectangle.save_to_file(None)
        self.assertEqual(self.read_file(), "[]")
        Rectangle.save_to_file([Rectangle(1, 2)])
        Rectangle.save_to_file([])
        self.assertEqual(self.read_file(), "[]")

    def test_save_to_file_only_its_own_file(self):
        """Only Rectangle.json is created by Rectangle.save_to_file."""
        Rectangle.save_to_file([Rectangle(1, 1)])
        self.assertEqual(sorted(f for f in os.listdir(".")
                                if f.endswith(".json")), ["Rectangle.json"])

    # ---- load_from_file (called on Rectangle) ----
    def test_load_from_file_when_file_does_not_exist(self):
        """Rectangle.load_from_file() gives [] if the file doesn't exist."""
        result = Rectangle.load_from_file()
        self.assertIs(type(result), list)
        self.assertEqual(result, [])

    def test_load_from_file_when_file_exists(self):
        """Rectangle.load_from_file() gives the saved instances."""
        objs = [Rectangle(1, 2), Rectangle(3, 4, 5, 6), Rectangle(7, 8, 9, 1)]
        Rectangle.save_to_file(objs)
        result = Rectangle.load_from_file()
        self.assertIs(type(result), list)
        self.assertEqual(len(result), len(objs))
        for loaded, original in zip(result, objs):
            self.assertIs(type(loaded), Rectangle)
            self.assertIsNot(loaded, original)
            self.assertEqual(loaded.to_dictionary(),
                             original.to_dictionary())

    def test_load_from_file_after_none_or_empty(self):
        """Rectangle.load_from_file() gives [] after saving None or []."""
        Rectangle.save_to_file(None)
        self.assertEqual(Rectangle.load_from_file(), [])
        Rectangle.save_to_file([])
        self.assertEqual(Rectangle.load_from_file(), [])

    def test_load_from_file_keeps_the_order(self):
        """The loaded instances are in the saved order."""
        objs = [Rectangle(1, 1, 0, 0, n) for n in (30, 10, 20)]
        Rectangle.save_to_file(objs)
        self.assertEqual([o.id for o in Rectangle.load_from_file()],
                         [30, 10, 20])

    def test_load_from_file_one_instance(self):
        """Rectangle.load_from_file() with a single instance."""
        original = Rectangle(1, 2)
        Rectangle.save_to_file([original])
        result = Rectangle.load_from_file()
        self.assertEqual(len(result), 1)
        self.assertEqual(str(result[0]), str(original))

    # ---- create (called on Rectangle) ----
    def test_create_all_attributes(self):
        """Rectangle.create sets all the attributes."""
        obj = Rectangle.create(id=5, width=3, height=4, x=1, y=2)
        self.assertIs(type(obj), Rectangle)
        self.assertEqual(
            (obj.id, obj.width, obj.height, obj.x, obj.y),
            (5, 3, 4, 1, 2))

    def test_create_from_to_dictionary(self):
        """Rectangle.create rebuilds an equivalent instance."""
        original = Rectangle(4, 5, 1, 2, 9)
        copy = Rectangle.create(**original.to_dictionary())
        self.assertIsNot(copy, original)
        self.assertEqual(copy.to_dictionary(), original.to_dictionary())


if __name__ == "__main__":
    unittest.main()
