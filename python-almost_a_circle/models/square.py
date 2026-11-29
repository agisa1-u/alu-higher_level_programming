#!/usr/bin/python3
"""Module that defines the Square class."""
from models.rectangle import Rectangle


class Square(Rectangle):
    """A square: a rectangle with the same width and height."""

    def __init__(self, size, x=0, y=0, id=None):
        """Initialize a square.

        Args:
            size: the size of the sides (integer > 0).
            x: the horizontal offset (integer >= 0).
            y: the vertical offset (integer >= 0).
            id: the id of the instance (see Base).
        """
        super().__init__(size, size, x, y, id)

    @property
    def size(self):
        """Get or set the size of the square."""
        return self.width

    @size.setter
    def size(self, value):
        """Set the width, then the height, with the same value."""
        self.width = value
        self.height = value

    def __str__(self):
        """Return [Square] (<id>) <x>/<y> - <size>."""
        return "[Square] ({}) {}/{} - {}".format(
            self.id, self.x, self.y, self.size)

    def update(self, *args, **kwargs):
        """Assign attributes from no-keyword or keyword arguments.

        Args:
            *args: the id, size, x and y, in this order.
            **kwargs: key/value attributes, skipped if args is not empty.
        """
        names = ["id", "size", "x", "y"]
        if args:
            for name, value in zip(names, args):
                setattr(self, name, value)
        else:
            for name, value in kwargs.items():
                if name in names:
                    setattr(self, name, value)

    def to_dictionary(self):
        """Return the dictionary representation of the square."""
        return {"id": self.id, "size": self.size, "x": self.x, "y": self.y}
