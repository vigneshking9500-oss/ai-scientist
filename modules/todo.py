from config import DATA_DIR, BASE_DIR
from core.logger import get_logger

logger = get_logger(__name__)
TODO_FILE = DATA_DIR / "todos.txt"
OLD_TODO_FILE = BASE_DIR / "todos.txt"

def _load():
    if not TODO_FILE.exists() and OLD_TODO_FILE.exists():
        TODO_FILE.write_text(OLD_TODO_FILE.read_text(encoding="utf-8"), encoding="utf-8")
    if not TODO_FILE.exists():
        return []
    return [line.strip() for line in TODO_FILE.read_text(encoding="utf-8").splitlines() if line.strip()]

def _save(tasks):
    TODO_FILE.write_text("\n".join(tasks) + ("\n" if tasks else ""), encoding="utf-8")

def add_todo_text(task):
    task = task.strip()
    if not task:
        return "Empty vela add panna mudiyaadhu Bro"
    tasks = _load()
    tasks.append(task)
    _save(tasks)
    logger.info("Todo added")
    return f"Add panniten Bro: {task}"

def get_todos_text():
    tasks = _load()
    if not tasks:
        return "Todo list empty Bro"
    return "\n".join(f"{i}. {task}" for i, task in enumerate(tasks, 1))

def delete_todo_number(num):
    tasks = _load()
    if num < 1 or num > len(tasks):
        return "Wrong number Bro"
    removed = tasks.pop(num - 1)
    _save(tasks)
    logger.info("Todo deleted")
    return f"Delete panniten: {removed}"

def add_todo():
    print(add_todo_text(input("Vela enna Bro? ")))

def view_todos():
    print(get_todos_text())

def delete_todo():
    view_todos()
    try:
        print(delete_todo_number(int(input("Delete panna vendiya number: "))))
    except ValueError:
        print("Wrong number Bro")

if __name__ == "__main__":
    print(get_todos_text())
    print("TODO OK")