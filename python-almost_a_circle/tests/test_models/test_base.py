#!/usr/bin/python3
"""Unittests for the Base class (models/base.py)."""
import json
import os
import unittest
from models.base import Base
from models.rectangle import Rectangle
from models.square import Square


class TestBase(unittest.TestCase):
    """Test cases for the Base class."""

    def setUp(self):
        """Reset the id counter and remove the JSON files."""
        Base._Base__nb_objects = 0
        self.remove_files()

    def tearDown(self):
        """Remove the JSON files created by the tests."""
        self.remove_files()

    @staticmethod
    def remove_files():
        """Remove the JSON files if they exist."""
        for name in ("Base.json", "Rectangle.json", "Square.json"):
            if os.path.exists(name):
                os.remove(name)

    @staticmethod
    def read(filename):
        """Return the content of a file."""
        with open(filename, "r", encoding="utf-8") as f:
            return f.read()

    # ---- documentation ----
    def test_docstrings(self):
        """The module, the class and its methods are documented."""
        import models.base
        self.assertTrue(len(models.base.__doc__) > 0)
        self.assertTrue(len(Base.__doc__) > 0)
        for name in ("__init__", "to_json_string", "save_to_file",
                     "from_json_string", "create", "load_from_file"):
            with self.subTest(method=name):
                self.assertTrue(len(getattr(Base, name).__doc__) > 0)

    # ---- __init__ ----
    def test_ids_are_incremented(self):
        """Instances without id get 1, 2, 3, ..."""
        self.assertEqual([Base().id, Base().id, Base().id], [1, 2, 3])

    def test_given_id(self):
        """A given id is assigned as is."""
        self.assertEqual(Base(12).id, 12)

    def test_given_id_does_not_increment(self):
        """A given id doesn't change the counter (task example)."""
        ids = [Base().id, Base().id, Base().id, Base(12).id, Base().id]
        self.assertEqual(ids, [1, 2, 3, 12, 4])

    def test_id_none(self):
        """id=None generates an id."""
        self.assertEqual(Base(None).id, 1)

    def test_id_zero(self):
        """0 is a valid id (it is not None)."""
        self.assertEqual(Base(0).id, 0)
        self.assertEqual(Base().id, 1)

    def test_id_negative(self):
        """A negative id is assigned as is."""
        self.assertEqual(Base(-5).id, -5)

    def test_id_not_an_integer(self):
        """The type of id is not checked."""
        for value in ("abc", 1.5, [1], {"a": 1}, (1, 2), True):
            with self.subTest(value=value):
                self.assertEqual(Base(value).id, value)

    def test_id_is_public(self):
        """id is a public attribute that can be changed."""
        b = Base()
        b.id = 98
        self.assertEqual(b.id, 98)

    def test_instance_dict(self):
        """Only the id attribute is created."""
        self.assertEqual(Base(5).__dict__, {"id": 5})

    def test_private_counter(self):
        """The counter is private and counts only generated ids."""
        Base()
        Base(10)
        Base()
        self.assertEqual(Base._Base__nb_objects, 2)
        self.assertFalse(hasattr(Base, "__nb_objects"))

    def test_too_many_arguments(self):
        """Two arguments are too many."""
        with self.assertRaises(TypeError):
            Base(1, 2)

    # ---- to_json_string ----
    def test_to_json_string_none(self):
        """None gives '[]'."""
        self.assertEqual(Base.to_json_string(None), "[]")

    def test_to_json_string_empty(self):
        """An empty list gives '[]'."""
        self.assertEqual(Base.to_json_string([]), "[]")

    def test_to_json_string_type(self):
        """The result is a string."""
        self.assertIs(type(Base.to_json_string([{"id": 1}])), str)

    def test_to_json_string_one_dictionary(self):
        """A list with one dictionary."""
        d = {"id": 1, "width": 10, "height": 7, "x": 2, "y": 8}
        self.assertEqual(json.loads(Base.to_json_string([d])), [d])

    def test_to_json_string_many_dictionaries(self):
        """A list with several dictionaries."""
        ds = [{"id": 1, "size": 3}, {"id": 2, "size": 4}, {"id": 3}]
        self.assertEqual(json.loads(Base.to_json_string(ds)), ds)

    def test_to_json_string_exact(self):
        """The exact JSON text."""
        self.assertEqual(Base.to_json_string([{"id": 1}]), '[{"id": 1}]')

    def test_to_json_string_with_rectangle_dictionary(self):
        """The dictionary of a Rectangle is serialized."""
        d = Rectangle(10, 7, 2, 8, 1).to_dictionary()
        self.assertEqual(json.loads(Base.to_json_string([d])), [d])

    def test_to_json_string_no_argument(self):
        """The argument is mandatory."""
        with self.assertRaises(TypeError):
            Base.to_json_string()

    def test_to_json_string_too_many_arguments(self):
        """Two arguments are too many."""
        with self.assertRaises(TypeError):
            Base.to_json_string([], [])

    def test_to_json_string_not_serializable(self):
        """A set cannot be serialized."""
        with self.assertRaises(TypeError):
            Base.to_json_string([{"a": {1, 2}}])

    # ---- from_json_string ----
    def test_from_json_string_none(self):
        """None gives an empty list."""
        self.assertEqual(Base.from_json_string(None), [])

    def test_from_json_string_empty(self):
        """An empty string gives an empty list."""
        self.assertEqual(Base.from_json_string(""), [])

    def test_from_json_string_empty_list(self):
        """'[]' gives an empty list."""
        self.assertEqual(Base.from_json_string("[]"), [])

    def test_from_json_string_type(self):
        """The result is a list."""
        self.assertIs(type(Base.from_json_string('[{"id": 1}]')), list)

    def test_from_json_string_one(self):
        """A list with one dictionary."""
        self.assertEqual(Base.from_json_string('[{"id": 89, "width": 10}]'),
                         [{"id": 89, "width": 10}])

    def test_from_json_string_many(self):
        """A list with several dictionaries."""
        ds = [{"id": 89, "width": 10, "height": 4},
              {"id": 7, "width": 1, "height": 7}]
        self.assertEqual(Base.from_json_string(json.dumps(ds)), ds)

    def test_from_json_string_round_trip(self):
        """to_json_string and from_json_string are inverse functions."""
        ds = [{"id": 1, "x": 2}, {"id": 2, "x": 3}]
        self.assertEqual(
            Base.from_json_string(Base.to_json_string(ds)), ds)

    def test_from_json_string_invalid(self):
        """An invalid JSON string raises a ValueError."""
        with self.assertRaises(ValueError):
            Base.from_json_string("[{")

    def test_from_json_string_no_argument(self):
        """The argument is mandatory."""
        with self.assertRaises(TypeError):
            Base.from_json_string()

    def test_from_json_string_too_many_arguments(self):
        """Two arguments are too many."""
        with self.assertRaises(TypeError):
            Base.from_json_string("[]", "[]")

    # ---- save_to_file ----
    def test_save_to_file_rectangles(self):
        """Rectangles are saved in Rectangle.json."""
        r1 = Rectangle(10, 7, 2, 8)
        r2 = Rectangle(2, 4)
        Rectangle.save_to_file([r1, r2])
        self.assertEqual(json.loads(self.read("Rectangle.json")),
                         [r1.to_dictionary(), r2.to_dictionary()])

    def test_save_to_file_squares(self):
        """Squares are saved in Square.json."""
        s1 = Square(5)
        s2 = Square(7, 9, 1)
        Square.save_to_file([s1, s2])
        self.assertEqual(json.loads(self.read("Square.json")),
                         [s1.to_dictionary(), s2.to_dictionary()])

    def test_save_to_file_none(self):
        """None saves an empty list."""
        Rectangle.save_to_file(None)
        self.assertEqual(self.read("Rectangle.json"), "[]")

    def test_save_to_file_empty_list(self):
        """An empty list saves an empty list."""
        Square.save_to_file([])
        self.assertEqual(self.read("Square.json"), "[]")

    def test_save_to_file_one_object(self):
        """A list with one object."""
        r = Rectangle(1, 2, 3, 4, 5)
        Rectangle.save_to_file([r])
        self.assertEqual(json.loads(self.read("Rectangle.json")),
                         [{"id": 5, "width": 1, "height": 2,
                           "x": 3, "y": 4}])

    def test_save_to_file_overwrites(self):
        """An existing file is overwritten."""
        Rectangle.save_to_file([Rectangle(1, 1), Rectangle(2, 2)])
        Rectangle.save_to_file([Rectangle(3, 3, 0, 0, 99)])
        content = json.loads(self.read("Rectangle.json"))
        self.assertEqual(len(content), 1)
        self.assertEqual(content[0]["id"], 99)

    def test_save_to_file_overwrites_with_none(self):
        """None overwrites an existing file with an empty list."""
        Rectangle.save_to_file([Rectangle(1, 1)])
        Rectangle.save_to_file(None)
        self.assertEqual(self.read("Rectangle.json"), "[]")

    def test_save_to_file_name_depends_on_class(self):
        """Each class has its own file."""
        Rectangle.save_to_file([Rectangle(1, 1)])
        self.assertTrue(os.path.exists("Rectangle.json"))
        self.assertFalse(os.path.exists("Square.json"))
        Square.save_to_file([Square(1)])
        self.assertTrue(os.path.exists("Square.json"))

    def test_save_to_file_base(self):
        """Base.json is used for the Base class."""
        Base.save_to_file(None)
        self.assertEqual(self.read("Base.json"), "[]")

    def test_save_to_file_uses_to_json_string(self):
        """The file content is the output of to_json_string."""
        r = Rectangle(10, 7, 2, 8, 1)
        Rectangle.save_to_file([r])
        self.assertEqual(self.read("Rectangle.json"),
                         Base.to_json_string([r.to_dictionary()]))

    def test_save_to_file_no_argument(self):
        """The argument is mandatory."""
        with self.assertRaises(TypeError):
            Rectangle.save_to_file()

    def test_save_to_file_too_many_arguments(self):
        """Two arguments are too many."""
        with self.assertRaises(TypeError):
            Rectangle.save_to_file([], [])

    def test_save_to_file_not_instances(self):
        """Objects without to_dictionary raise an AttributeError."""
        with self.assertRaises(AttributeError):
            Rectangle.save_to_file([1, 2])

    # ---- create ----
    def test_create_rectangle(self):
        """A Rectangle is created from a dictionary."""
        r1 = Rectangle(3, 5, 1, 2, 7)
        r2 = Rectangle.create(**r1.to_dictionary())
        self.assertIs(type(r2), Rectangle)
        self.assertEqual(r2.to_dictionary(), r1.to_dictionary())

    def test_create_square(self):
        """A Square is created from a dictionary."""
        s1 = Square(4, 1, 2, 9)
        s2 = Square.create(**s1.to_dictionary())
        self.assertIs(type(s2), Square)
        self.assertEqual(s2.to_dictionary(), s1.to_dictionary())

    def test_create_is_a_new_object(self):
        """The created object is not the original one."""
        r1 = Rectangle(3, 5, 1)
        r2 = Rectangle.create(**r1.to_dictionary())
        self.assertIsNot(r1, r2)
        self.assertNotEqual(r1, r2)
        self.assertEqual(str(r1), str(r2))

    def test_create_partial_dictionary(self):
        """Missing attributes keep the dummy values."""
        r = Rectangle.create(id=89, width=10, height=4)
        self.assertEqual(str(r), "[Rectangle] (89) 0/0 - 10/4")
        s = Square.create(id=5, size=3)
        self.assertEqual(str(s), "[Square] (5) 0/0 - 3")

    def test_create_empty_dictionary(self):
        """An empty dictionary gives the dummy instance."""
        r = Rectangle.create()
        self.assertEqual((r.width, r.height, r.x, r.y), (1, 1, 0, 0))
        s = Square.create()
        self.assertEqual((s.size, s.x, s.y), (1, 0, 0))

    def test_create_validates_values(self):
        """The values go through the validation of update."""
        with self.assertRaises(TypeError):
            Rectangle.create(width="10", height=2)
        with self.assertRaises(ValueError):
            Square.create(size=-4)

    def test_create_uses_a_dummy_instance(self):
        """The dummy instance consumes an id from the counter."""
        Rectangle.create(id=89, width=2, height=2)
        self.assertEqual(Base().id, 2)

    def test_create_unknown_attributes_ignored(self):
        """Unknown keys are not added as attributes."""
        r = Rectangle.create(id=1, width=2, height=3, color="red")
        self.assertFalse(hasattr(r, "color"))

    def test_create_base_has_no_update(self):
        """Base has no update method."""
        with self.assertRaises(AttributeError):
            Base.create(id=1)

    # ---- load_from_file ----
    def test_load_from_file_missing(self):
        """A missing file gives an empty list."""
        self.assertEqual(Rectangle.load_from_file(), [])
        self.assertEqual(Square.load_from_file(), [])

    def test_load_from_file_rectangles(self):
        """Rectangles are loaded from Rectangle.json."""
        r1 = Rectangle(10, 7, 2, 8)
        r2 = Rectangle(2, 4)
        Rectangle.save_to_file([r1, r2])
        loaded = Rectangle.load_from_file()
        self.assertEqual([r.to_dictionary() for r in loaded],
                         [r1.to_dictionary(), r2.to_dictionary()])
        for r in loaded:
            self.assertIs(type(r), Rectangle)

    def test_load_from_file_squares(self):
        """Squares are loaded from Square.json."""
        s1 = Square(5)
        s2 = Square(7, 9, 1)
        Square.save_to_file([s1, s2])
        loaded = Square.load_from_file()
        self.assertEqual([s.to_dictionary() for s in loaded],
                         [s1.to_dictionary(), s2.to_dictionary()])
        for s in loaded:
            self.assertIs(type(s), Square)

    def test_load_from_file_new_objects(self):
        """The loaded objects are new objects."""
        r1 = Rectangle(1, 1)
        Rectangle.save_to_file([r1])
        loaded = Rectangle.load_from_file()
        self.assertIsNot(loaded[0], r1)

    def test_load_from_file_empty_list(self):
        """A file with '[]' gives an empty list."""
        Rectangle.save_to_file([])
        self.assertEqual(Rectangle.load_from_file(), [])

    def test_load_from_file_empty_file(self):
        """An empty file gives an empty list."""
        with open("Rectangle.json", "w", encoding="utf-8"):
            pass
        self.assertEqual(Rectangle.load_from_file(), [])

    def test_load_from_file_depends_on_class(self):
        """Each class reads its own file."""
        Rectangle.save_to_file([Rectangle(1, 1)])
        self.assertEqual(Square.load_from_file(), [])
        self.assertEqual(len(Rectangle.load_from_file()), 1)

    def test_load_from_file_invalid_json(self):
        """An invalid file raises a ValueError."""
        with open("Rectangle.json", "w", encoding="utf-8") as f:
            f.write("[{")
        with self.assertRaises(ValueError):
            Rectangle.load_from_file()

    def test_load_from_file_ids_after_load(self):
        """Loading creates dummy instances (task example: ids 5 and 6)."""
        Rectangle.save_to_file([Rectangle(10, 7, 2, 8), Rectangle(2, 4)])
        Rectangle.load_from_file()
        self.assertEqual(Square(5).id, 5)

    def test_load_from_file_too_many_arguments(self):
        """No argument is expected."""
        with self.assertRaises(TypeError):
            Rectangle.load_from_file(1)

    # ---- Base called directly ----
    def test_save_to_file_base_empty_list(self):
        """Base.save_to_file([]) creates Base.json with '[]'."""
        Base.save_to_file([])
        self.assertEqual(self.read("Base.json"), "[]")

    def test_save_to_file_base_none_creates_only_base_json(self):
        """Base.save_to_file(None) creates only Base.json."""
        Base.save_to_file(None)
        self.assertEqual(sorted(f for f in os.listdir(".")
                                if f.endswith(".json")), ["Base.json"])

    def test_save_to_file_exact_content(self):
        """The exact content written for each class."""
        Rectangle.save_to_file([Rectangle(1, 2)])
        self.assertEqual(self.read("Rectangle.json"),
                         '[{"id": 1, "width": 1, "height": 2, '
                         '"x": 0, "y": 0}]')
        Square.save_to_file([Square(3)])
        self.assertEqual(self.read("Square.json"),
                         '[{"id": 2, "size": 3, "x": 0, "y": 0}]')

    def test_save_to_file_none_exact_content(self):
        """None writes exactly '[]' for each class."""
        for cls in (Base, Rectangle, Square):
            with self.subTest(cls=cls.__name__):
                cls.save_to_file(None)
                self.assertEqual(self.read(cls.__name__ + ".json"), "[]")

    def test_save_to_file_empty_list_exact_content(self):
        """An empty list writes exactly '[]' for each class."""
        for cls in (Base, Rectangle, Square):
            with self.subTest(cls=cls.__name__):
                cls.save_to_file([])
                self.assertEqual(self.read(cls.__name__ + ".json"), "[]")

    def test_load_from_file_base_missing(self):
        """Base.load_from_file() gives [] if Base.json doesn't exist."""
        result = Base.load_from_file()
        self.assertIs(type(result), list)
        self.assertEqual(result, [])

    def test_load_from_file_base_empty_list(self):
        """Base.load_from_file() gives [] if Base.json contains '[]'."""
        Base.save_to_file(None)
        self.assertEqual(Base.load_from_file(), [])

    def test_load_from_file_base_with_dictionaries(self):
        """Base has no update method, so it cannot be loaded."""
        with open("Base.json", "w", encoding="utf-8") as f:
            f.write('[{"id": 1}]')
        with self.assertRaises(AttributeError):
            Base.load_from_file()

    def test_load_from_file_types(self):
        """Each class loads its own type of instances."""
        Rectangle.save_to_file([Rectangle(1, 1), Rectangle(2, 2)])
        Square.save_to_file([Square(1), Square(2), Square(3)])
        self.assertEqual([type(o) for o in Rectangle.load_from_file()],
                         [Rectangle, Rectangle])
        self.assertEqual([type(o) for o in Square.load_from_file()],
                         [Square, Square, Square])

    def test_to_and_from_json_string_through_subclasses(self):
        """The static methods can be called on the subclasses."""
        for cls in (Rectangle, Square):
            with self.subTest(cls=cls.__name__):
                self.assertEqual(cls.to_json_string(None), "[]")
                self.assertEqual(cls.to_json_string([]), "[]")
                self.assertEqual(cls.from_json_string(None), [])
                self.assertEqual(cls.from_json_string(""), [])
                self.assertEqual(cls.from_json_string("[]"), [])
                self.assertEqual(
                    cls.from_json_string(cls.to_json_string([{"id": 1}])),
                    [{"id": 1}])


if __name__ == "__main__":
    unittest.main()
