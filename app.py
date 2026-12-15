"""Command-line to-do list. Tasks live in memory and persist in todos.csv."""

import csv
import os

TODOS_FILE = "todos.csv"

todos = []


def add_one_task(title):
    """Append a task to the in-memory list. Returns False if the title is blank."""
    title = title.strip()
    if not title:
        return False
    todos.append(title)
    return True


def print_list():
    """Print every pending task with its 1-based position."""
    if not todos:
        print("No pending tasks.")
        return
    for position, title in enumerate(todos, start=1):
        print(f"{position}. {title}")


def delete_task(number_to_delete):
    """Remove the task at the given 1-based position. Returns False if it does not exist."""
    if not 1 <= number_to_delete <= len(todos):
        return False
    todos.pop(number_to_delete - 1)
    return True


def save_todos():
    """Write the current tasks to todos.csv, one task per row."""
    with open(TODOS_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        for title in todos:
            writer.writerow([title])


def load_todos():
    """Replace the in-memory list with the tasks stored in todos.csv.

    Returns the number of tasks loaded. A missing file means an empty list.
    """
    todos.clear()
    if not os.path.exists(TODOS_FILE):
        return 0
    with open(TODOS_FILE, "r", newline="", encoding="utf-8") as file:
        for row in csv.reader(file):
            if row and row[0].strip():
                todos.append(row[0])
    return len(todos)


def ask_number(prompt):
    """Ask for an integer. Returns None when the input is not a number."""
    try:
        return int(input(prompt))
    except ValueError:
        return None


def main():
    """Run the interactive menu until the user exits."""
    count = load_todos()
    print(f"Loaded {count} task(s) from {TODOS_FILE}.")

    while True:
        print("\nTO-DO LIST")
        print("1. Add task")
        print("2. Show tasks")
        print("3. Delete task")
        print("4. Save tasks")
        print("5. Load tasks")
        print("6. Exit")

        try:
            option = input("Choose an option: ").strip()
        except EOFError:
            option = "6"

        if option == "1":
            if add_one_task(input("Task title: ")):
                print("Task added.")
            else:
                print("The title cannot be empty.")
        elif option == "2":
            print_list()
        elif option == "3":
            print_list()
            number = ask_number("Position to delete: ")
            if number is None:
                print("Enter a whole number.")
            elif delete_task(number):
                print("Task deleted.")
            else:
                print(f"No task at position {number}.")
        elif option == "4":
            save_todos()
            print(f"Saved {len(todos)} task(s) to {TODOS_FILE}.")
        elif option == "5":
            print(f"Loaded {load_todos()} task(s) from {TODOS_FILE}.")
        elif option == "6":
            save_todos()
            print(f"Saved {len(todos)} task(s). Goodbye.")
            break
        else:
            print("Invalid option. Choose 1 to 6.")


if __name__ == "__main__":
    main()
