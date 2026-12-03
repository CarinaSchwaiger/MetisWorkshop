class TodoList:
    def __init__(self) -> None:
        self.tasks: list[dict[str, str | bool]] = []

    def add_task(self, title: str) -> None:
        self.tasks.append({"title": title, "done": False})

    def complete_task(self, index: int) -> None:
        if 0 <= index < len(self.tasks):
            self.tasks[index]["done"] = True

    def show_tasks(self) -> None:
        if not self.tasks:
            print("No tasks yet.")
            return

        for i, task in enumerate(self.tasks):
            status = "x" if task["done"] else " "
            print(f"{i}. [{status}] {task['title']}")


def main() -> None:
    board = TodoList()
    board.add_task("Fork the workshop repository")
    board.add_task("Clone the repository to your local machine")
    board.add_task("Create a new branch")
    board.add_task("Make changes and commit")
    board.add_task("Push changes to GitHub")
    board.complete_task(0)
    board.show_tasks()


if __name__ == "__main__":
    main()