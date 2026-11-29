#!/usr/bin/python3
"""Module that defines the Base class.

The Base class manages the id attribute of all the other classes
of the project and handles their JSON (de)serialization.
"""
import json


class Base:
    """Base of all the classes of the project.

    Private class attribute:
        __nb_objects: number of instances created without an id.
    """

    __nb_objects = 0

    def __init__(self, id=None):
        """Initialize an instance.

        Args:
            id: the id of the instance. If None, the id is generated
                by incrementing the private class attribute __nb_objects.
        """
        if id is not None:
            self.id = id
        else:
            Base.__nb_objects += 1
            self.id = Base.__nb_objects

    @staticmethod
    def to_json_string(list_dictionaries):
        """Return the JSON string representation of a list of dictionaries.

        Args:
            list_dictionaries: a list of dictionaries (or None).

        Returns:
            "[]" if list_dictionaries is None or empty, else its JSON string.
        """
        if list_dictionaries is None or len(list_dictionaries) == 0:
            return "[]"
        return json.dumps(list_dictionaries)

    @classmethod
    def save_to_file(cls, list_objs):
        """Write the JSON string representation of a list of instances.

        The file is named <Class name>.json and is overwritten if it exists.

        Args:
            list_objs: a list of instances that inherit from Base (or None).
        """
        filename = cls.__name__ + ".json"
        if list_objs is None:
            list_objs = []
        dictionaries = [obj.to_dictionary() for obj in list_objs]
        with open(filename, "w", encoding="utf-8") as f:
            f.write(cls.to_json_string(dictionaries))

    @staticmethod
    def from_json_string(json_string):
        """Return the list represented by a JSON string.

        Args:
            json_string: a string representing a list of dictionaries.

        Returns:
            An empty list if json_string is None or empty, else the list.
        """
        if json_string is None or len(json_string) == 0:
            return []
        return json.loads(json_string)

    @classmethod
    def create(cls, **dictionary):
        """Return an instance with all its attributes already set.

        A "dummy" instance is created first, then updated with the
        values of the dictionary.

        Args:
            **dictionary: the attributes (key/value) of the instance.
        """
        if cls.__name__ == "Rectangle":
            dummy = cls(1, 1)
        elif cls.__name__ == "Square":
            dummy = cls(1)
        else:
            dummy = cls()
        dummy.update(**dictionary)
        return dummy

    @classmethod
    def load_from_file(cls):
        """Return a list of instances loaded from <Class name>.json.

        Returns:
            An empty list if the file doesn't exist, else the instances.
        """
        filename = cls.__name__ + ".json"
        try:
            with open(filename, "r", encoding="utf-8") as f:
                content = f.read()
        except FileNotFoundError:
            return []
        return [cls.create(**d) for d in cls.from_json_string(content)]
