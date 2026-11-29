# python-test_driven_development

Test Driven Development: documenting and testing functions with docstrings, doctests (`tests/*.txt`) and `unittest`.

| File | Description |
| --- | --- |
| `0-add_integer.py` | `add_integer(a, b=98)`: add 2 integers (floats are cast first) — tests: `tests/0-add_integer.txt` |
| `2-matrix_divided.py` | `matrix_divided(matrix, div)`: divide all the elements of a matrix — tests: `tests/2-matrix_divided.txt` |
| `3-say_my_name.py` | `say_my_name(first_name, last_name="")`: print `My name is <first name> <last name>` — tests: `tests/3-say_my_name.txt` |
| `4-print_square.py` | `print_square(size)`: print a square with `#` — tests: `tests/4-print_square.txt` |
| `5-text_indentation.py` | `text_indentation(text)`: 2 new lines after `.`, `?` and `:` — tests: `tests/5-text_indentation.txt` |
| `6-max_integer.py` | `max_integer(list=[])`: the function tested by the unittests |
| `tests/6-max_integer_test.py` | Unittests for `max_integer` |

Run the doctests from this directory:

```
python3 -m doctest -v ./tests/0-add_integer.txt
```

Run the unittests from this directory:

```
python3 -m unittest tests.6-max_integer_test
```
