import json
import os
from datetime import datetime

DATA_FILE = "todos.json"


def load_todos():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return []


def save_todos(todos):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(todos, f, indent=2)


def print_header():
    print("=" * 40)
    print("      Python To-Do List App")
    print("=" * 40)


def format_priority(priority: str) -> str:
    mapping = {"low": "Low", "medium": "Medium", "high": "High"}
    return mapping.get(priority, "Medium")


def list_todos(todos):
    if not todos:
        print("No tasks yet. Add one!")
        return

    print("\nYour tasks:")
    for i, todo in enumerate(todos, start=1):
        status = "[x]" if todo.get("done") else "[ ]"
        created = todo.get("created_at", "")
        priority = todo.get("priority", "medium")
        due_date = todo.get("due_date") or "-"
        notes = todo.get("notes") or ""
        print(
            f"{i}. {status} {todo.get('title', '')} "
            f"(prio: {format_priority(priority)}, due: {due_date}, created: {created})"
        )
        if notes:
            print(f"    Notes: {notes}")
    print()


def prompt_priority(existing: str | None = None) -> str:
    current = existing or "medium"
    print("Choose priority: [l]ow, [m]edium, [h]igh")
    print(f"Press Enter to keep current ({format_priority(current)}).")
    choice = input("> ").strip().lower()

    if not choice:
        return current

    mapping = {
        "l": "low",
        "low": "low",
        "1": "low",
        "m": "medium",
        "med": "medium",
        "medium": "medium",
        "2": "medium",
        "h": "high",
        "high": "high",
        "3": "high",
    }
    return mapping.get(choice, current)


def prompt_due_date(existing: str | None = None) -> str | None:
    print("Enter due date in YYYY-MM-DD format, or leave blank for none.")
    if existing:
        print(f"Current due date: {existing}. Press Enter to keep it or type new value.")
    raw = input("> ").strip()

    if not raw:
        return existing

    try:
        datetime.strptime(raw, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format. Keeping existing value.")
        return existing

    return raw


def add_todo(todos):
    title = input("Enter a new task: ").strip()
    if not title:
        print("Task cannot be empty.")
        return

    print("\nSet task priority:")
    priority = prompt_priority("medium")

    print("\nSet due date (optional):")
    due_date = prompt_due_date(None)

    notes = input("\nAdd any notes (optional, press Enter to skip): ").strip()

    todos.append(
        {
            "title": title,
            "done": False,
            "priority": priority,
            "due_date": due_date,
            "notes": notes,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        }
    )
    print("Task added!")


def toggle_todo(todos):
    if not todos:
        print("No tasks to update.")
        return
    try:
        index = int(input("Enter task number to toggle complete: ")) - 1
    except ValueError:
        print("Please enter a valid number.")
        return

    if 0 <= index < len(todos):
        todos[index]["done"] = not todos[index].get("done", False)
        state = "complete" if todos[index]["done"] else "incomplete"
        print(f"Marked '{todos[index].get('title', '')}' as {state}.")
    else:
        print("Task number out of range.")


def delete_todo(todos):
    if not todos:
        print("No tasks to delete.")
        return
    try:
        index = int(input("Enter task number to delete: ")) - 1
    except ValueError:
        print("Please enter a valid number.")
        return

    if 0 <= index < len(todos):
        todo = todos[index]
        confirm = (
            input(f"Are you sure you want to delete '{todo.get('title', '')}'? (y/N): ")
            .strip()
            .lower()
        )
        if confirm in ("y", "yes"):
            removed = todos.pop(index)
            print(f"Deleted: {removed.get('title', '')}")
        else:
            print("Deletion cancelled.")
    else:
        print("Task number out of range.")


def edit_todo(todos):
    if not todos:
        print("No tasks to edit.")
        return
    try:
        index = int(input("Enter task number to edit: ")) - 1
    except ValueError:
        print("Please enter a valid number.")
        return

    if not (0 <= index < len(todos)):
        print("Task number out of range.")
        return

    todo = todos[index]
    while True:
        print("\nEditing task:")
        list_todos([todo])
        print("What would you like to edit?")
        print("1. Title")
        print("2. Priority")
        print("3. Due date")
        print("4. Notes")
        print("5. Done")
        choice = input("> ").strip()

        if choice == "1":
            new_title = input("Enter new title (leave blank to keep current): ").strip()
            if new_title:
                todo["title"] = new_title
                print("Title updated.")
        elif choice == "2":
            todo["priority"] = prompt_priority(todo.get("priority", "medium"))
            print("Priority updated.")
        elif choice == "3":
            todo["due_date"] = prompt_due_date(todo.get("due_date"))
            print("Due date updated.")
        elif choice == "4":
            new_notes = input("Enter notes (leave blank to clear): ").strip()
            todo["notes"] = new_notes
            print("Notes updated.")
        elif choice == "5":
            break
        else:
            print("Invalid choice. Please select 1-5.")


def clear_completed(todos):
    completed = [t for t in todos if t.get("done")]
    if not completed:
        print("No completed tasks to clear.")
        return

    confirm = (
        input(f"Clear {len(completed)} completed task(s)? This cannot be undone. (y/N): ")
        .strip()
        .lower()
    )
    if confirm in ("y", "yes"):
        todos[:] = [t for t in todos if not t.get("done")]
        print("Cleared completed tasks.")
    else:
        print("Operation cancelled.")


def main():
    todos = load_todos()

    while True:
        print_header()
        list_todos(todos)
        print("Choose an option:")
        print("1. Add task")
        print("2. Toggle task complete/incomplete")
        print("3. Delete task")
        print("4. Edit task (title/priority/due date/notes)")
        print("5. Clear all completed tasks")
        print("6. Quit")

        choice = input("> ").strip()
        if choice == "1":
            add_todo(todos)
        elif choice == "2":
            toggle_todo(todos)
        elif choice == "3":
            delete_todo(todos)
        elif choice == "4":
            edit_todo(todos)
        elif choice == "5":
            clear_completed(todos)
        elif choice == "6":
            save_todos(todos)
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-6.")

        save_todos(todos)
        input("\nPress Enter to continue...")
        os.system("cls" if os.name == "nt" else "clear")


if __name__ == "__main__":
    main()
