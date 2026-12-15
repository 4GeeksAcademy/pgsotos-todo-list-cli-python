# To-Do List CLI (Python)

Terminal to-do list for operations coordinators. Add tasks, list them with numeric positions, delete by position, and keep them in `todos.csv` between sessions. Standard library only.

## Run

```bash
python3 app.py   # interactive menu
python3 test.py  # unit tests
```

Requires Python 3.10 or newer.

## Menu

| Option | Action |
|---|---|
| 1 | Add a task by title (blank titles are rejected) |
| 2 | Show tasks with positions (`1. title`) |
| 3 | Delete a task by position (invalid positions are reported) |
| 4 | Save to `todos.csv` |
| 5 | Reload from `todos.csv` |
| 6 | Exit (saves automatically) |

Tasks are loaded from `todos.csv` at startup. A missing file means an empty list. Editing tasks is out of scope: delete and add again.

## Functions (`app.py`)

`add_one_task(title)`, `print_list()`, `delete_task(number_to_delete)`, `save_todos()`, `load_todos()`.
