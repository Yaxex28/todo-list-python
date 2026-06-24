# CLI To-Do List

A simple command-line to-do list manager written in Python. Tasks are stored persistently in a local JSON file, so they're still there the next time you run the program.

## Features

- Add tasks
- View tasks (pending tasks shown first, completed tasks sorted to the bottom)
- Mark tasks as complete
- Delete a single task
- Delete all tasks
- Persistent storage — tasks are saved to `tasks.json` automatically after every change
- Basic input validation (won't crash if you type a letter where a number is expected)

## Requirements

- Python 3.x
- No external libraries — uses only the built-in `json` module

## Usage

Run the script from your terminal:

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

Type the number of the action you want and follow the prompts.

### Example session

```
Choose an Option : 1
Task Name: Finish HTB module
Added : Finish HTB module

Choose an Option : 2
1. [ ] Finish HTB module

Choose an Option : 3
Task Number to Complete: 1
Marked as done: Finish HTB module

Choose an Option : 2
1. [✔️] Finish HTB module
```

## How it works

- Each task is stored as a dictionary: `{"name": "...", "done": False}`
- All tasks live in a list called `tasks`, held in memory while the program runs
- `tasks.json` is the on-disk copy — it's read once at startup (`load_tasks()`) and rewritten after every change (`save_tasks()`)
- `view_tasks()` displays pending tasks before completed ones, but keeps each task's original number stable so "task 3" always refers to the same task regardless of display order
- Typing an invalid menu option, or a non-numeric value where a task number is expected, shows an error message instead of crashing

## File structure

```
todo.py        # main program
tasks.json     # auto-generated on first run, stores your tasks
```

`tasks.json` is created automatically the first time you add a task — you don't need to create it yourself.

## Possible next steps

- Task priorities (high/medium/low)
- Due dates
- Confirmation prompt before "Delete All"
- Edit an existing task's name
- Command-line arguments (e.g. `python todo.py add "buy milk"`) instead of the interactive menu
