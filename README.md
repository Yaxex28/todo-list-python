# Python To-Do List (CLI + GUI)

A simple to-do list manager written in Python, available in two forms:

- **`todo.py`** — command-line version
- **`todo_gui.py`** — desktop GUI version, built with Tkinter

Both share the same underlying logic (add, complete, delete, save/load) and read/write the same `tasks.json` file, so you can use either one interchangeably.

## Features

- Add tasks, each with a priority (high / medium / low)
- View tasks — pending tasks shown before completed ones, sorted by priority within each group
- Mark tasks as complete
- Delete a single task
- Delete all tasks
- Persistent storage — tasks are saved to `tasks.json` automatically after every change
- Input validation (won't crash on bad input)

## Requirements

- Python 3.x
- No external libraries — uses only the built-in `json` module (and `tkinter`, which ships with most Python installs, for the GUI version)

## Usage

### CLI version

```
python todo.py
```

You'll see a menu:

```
 ----TO-DO LIST----
1. Add Task
2. View Tasks
3. Complete Task
4. Delete Task
5. Delete All Task
6. Quit
Choose an Option :
```

Type the number of the action you want and follow the prompts. When adding a task, you'll also be asked for a priority (`high`, `medium`, or `low`) — anything else defaults to `medium`.

#### Example session

```
Choose an Option : 1
Task Name: Finish HTB module
priority (high/medium/low): high
Added : Finish HTB module
Priority : high

Choose an Option : 2
1. [ ] (high) Finish HTB module

Choose an Option : 3
Task Number to Complete: 1
Marked as done: Finish HTB module

Choose an Option : 2
1. [✔️] (high) Finish HTB module
```

### GUI version

```
python todo_gui.py
```

This opens a window with:
- A list of your current tasks (auto-loaded from `tasks.json`)
- A text box + priority dropdown + "Add Task" button to create new tasks
- "Complete", "Delete", and "Delete All" buttons that act on whichever task is currently selected in the list

To complete or delete a task, click on it in the list first to select it, then click the relevant button.

## How it works

- Each task is stored as a dictionary: `{"name": "...", "done": False, "priority": "medium"}`
- All tasks live in a list called `tasks`, held in memory while the program runs
- `tasks.json` is the on-disk copy — it's read once at startup (`load_tasks()`) and rewritten after every change (`save_tasks()`)
- Tasks are sorted for display using a two-level sort: done-status first (pending always shown before completed), then priority (high → medium → low) as a tiebreaker within each group
- The CLI and GUI versions both call the same kind of logic for sorting/saving — the GUI just reads input from widgets (`Entry`, `OptionMenu`, listbox selection) instead of `input()`, and displays output in a `Listbox` instead of `print()`
- In the GUI, since the listbox displays tasks in *sorted* order but each line keeps showing the task's original number, selecting a task means: read the listbox text, pull out the leading number, and convert it back into the real index in the `tasks` list

## File structure

```
todo.py          # CLI version
todo_gui.py      # GUI version (Tkinter)
tasks.json       # auto-generated on first run, stores your tasks (shared by both versions)
```

`tasks.json` is created automatically the first time you add a task — you don't need to create it yourself. It's excluded from this repo via `.gitignore` since it's personal data, not source code.

## Possible next steps

- Due dates
- Confirmation prompt before "Delete All"
- Edit an existing task's name
- Command-line arguments (e.g. `python todo.py add "buy milk"`) instead of the interactive menu
- Filter/search tasks by keyword or category
