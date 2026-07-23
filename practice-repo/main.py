"""Entry point that ties the small modules together."""

import calculator
import string_utils
from todo import TodoList

APP_NAME = "Git Practice Toolbox"
VERSION = "1.0.0"


def show_banner():
    print(f"=== {APP_NAME} v{VERSION} ===")


def demo_calculator():
    print("\n-- calculator --")
    print("12 + 30 =", calculator.add(12, 30))
    print("100 / 4 =", calculator.divide(100, 4))


def demo_strings():
    print("\n-- strings --")
    print(string_utils.reverse("commit"))
    print(string_utils.capitalize_words("merge and rebase"))


def demo_todo():
    print("\n-- todo --")
    todo = TodoList()
    todo.add("write a feature branch")
    todo.add("squash the commits")
    todo.complete(1)
    todo.show()


def main():
    show_banner()
    demo_calculator()
    demo_strings()
    demo_todo()


if __name__ == "__main__":
    main()
