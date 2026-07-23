"""Plain assert-based checks. Run: python test_toolbox.py"""

import calculator
import string_utils
from todo import TodoList


def test_calculator():
    assert calculator.add(2, 3) == 5
    assert calculator.subtract(9, 4) == 5
    assert calculator.multiply(3, 5) == 15
    assert calculator.divide(10, 2) == 5


def test_string_utils():
    assert string_utils.reverse("abc") == "cba"
    assert string_utils.is_palindrome("racecar")
    assert string_utils.count_vowels("banana") == 3
    assert string_utils.capitalize_words("git is fun") == "Git Is Fun"


def test_todo():
    todo = TodoList()
    todo.add("first task")
    todo.complete(0)
    assert todo.items[0]["done"] is True
    assert len(todo.items) == 1


if __name__ == "__main__":
    test_calculator()
    test_string_utils()
    test_todo()
    print("All tests passed.")
