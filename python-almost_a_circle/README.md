# python-almost_a_circle

Classes, inheritance, JSON serialization and unit tests: a `Base` class that manages ids and JSON files, a `Rectangle` and a `Square`.

## Structure

| File | Description |
| --- | --- |
| `models/__init__.py` | Makes `models` a package (empty) |
| `models/base.py` | `Base`: id management, `to_json_string`, `from_json_string`, `save_to_file`, `create`, `load_from_file` |
| `models/rectangle.py` | `Rectangle(Base)`: validated `width`, `height`, `x`, `y`, `area`, `display`, `__str__`, `update`, `to_dictionary` |
| `models/square.py` | `Square(Rectangle)`: `size`, `__str__`, `update`, `to_dictionary` |
| `tests/test_models/test_base.py` | Unit tests of `Base` |
| `tests/test_models/test_rectangle.py` | Unit tests of `Rectangle` |
| `tests/test_models/test_square.py` | Unit tests of `Square` |

## Usage

```python
from models.rectangle import Rectangle
from models.square import Square

r = Rectangle(10, 7, 2, 8)
print(r)                       # [Rectangle] (1) 2/8 - 10/7
Rectangle.save_to_file([r])    # writes Rectangle.json
print(Rectangle.load_from_file()[0])
```

## Tests

Run all the unit tests from this directory:

```
python3 -m unittest discover tests
```

Check the style with `pycodestyle models tests`.
