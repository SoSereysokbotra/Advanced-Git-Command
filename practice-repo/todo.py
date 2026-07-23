"""A tiny in-memory todo list."""


class TodoList:
    def __init__(self):
        self.items = []

    def add(self, task):
        self.items.append({"task": task, "done": False})

    def complete(self, index):
        self.items[index]["done"] = True

    def remove(self, index):
        return self.items.pop(index)

    def show(self):
        for i, item in enumerate(self.items):
            mark = "x" if item["done"] else " "
            print(f"[{mark}] {i}. {item['task']}")


if __name__ == "__main__":
    todo = TodoList()
    todo.add("learn git rebase")
    todo.add("learn git cherry-pick")
    todo.complete(0)
    todo.show()
