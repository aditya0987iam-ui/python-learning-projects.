"""A small command-line to-do list app. Uses only Python's standard library."""

import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("tasks.json")


def load_tasks():
    """Load saved tasks, or return an empty list if no data exists yet."""
    if not DATA_FILE.exists():
        return []

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            tasks = json.load(file)
            return tasks if isinstance(tasks, list) else []
    except (json.JSONDecodeError, OSError):
        print("Warning: Could not read saved tasks. Starting with an empty list.")
        return []


def save_tasks(tasks):
    """Save tasks to a JSON file."""
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2, ensure_ascii=False)


def show_tasks(tasks):
    """Display all tasks with their completion status."""
    if not tasks:
        print("\nYour list is empty. Add a task to get started.")
        return

    print("\nYour tasks:")
    for number, task in enumerate(tasks, start=1):
        status = "✓" if task["done"] else " "
        print(f"{number}. [{status}] {task['title']}")


def add_task(tasks):
    title = input("Enter a task: ").strip()
    if not title:
        print("Task cannot be empty.")
        return

    tasks.append({"title": title, "done": False})
    save_tasks(tasks)
    print("Task added.")


def choose_task(tasks, action):
    if not tasks:
        print("There are no tasks to update.")
        return None

    show_tasks(tasks)
    try:
        number = int(input(f"Enter the task number to {action}: "))
        if 1 <= number <= len(tasks):
            return number - 1
    except ValueError:
        pass

    print("Please enter a valid task number.")
    return None


def complete_task(tasks):
    index = choose_task(tasks, "mark complete")
    if index is not None:
        tasks[index]["done"] = True
        save_tasks(tasks)
        print("Task marked as complete.")


def delete_task(tasks):
    index = choose_task(tasks, "delete")
    if index is not None:
        removed = tasks.pop(index)
        save_tasks(tasks)
        print(f"Deleted: {removed['title']}")


def main():
    tasks = load_tasks()

    while True:
        print("\n=== Python To-Do List ===")
        print("1. View tasks")
        print("2. Add a task")
        print("3. Mark a task complete")
        print("4. Delete a task")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Please choose a number from 1 to 5.")


if __name__ == "__main__":
    main()
