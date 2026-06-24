import tkinter as tk
import json

TASKS_FILE = "tasks.json"
tasks = []

def load_tasks():
    global tasks 
    try:
        with open(TASKS_FILE,"r") as f:
            tasks= json.load(f)
    except FileNotFoundError:
        tasks = []        

def save_tasks():
    with open(TASKS_FILE,"w") as f:
        json.dump(tasks,f,indent=2)

def refresh_listbox():
    listbox.delete(0,tk.END)    
    priority_order = {"high":0, "medium": 1, "low": 2}
    sorted_tasks = sorted(
           enumerate(tasks, start=1),
            key= lambda pair: (pair[1]["done"],priority_order.get(pair[1].get("priority","medium"),1))
    )
    for index,task in sorted_tasks:
        status = "✔️" if task["done"] else " "
        priority = task.get("priority","medium")
        listbox.insert(tk.END,f"{index}. [{status}] ({priority}) {task['name']}")

load_tasks()

root = tk.Tk()
root.title("TO-DO List")
root.geometry("400x500")
listbox = tk.Listbox(root, width=50)
listbox.pack(pady=10)

entry_frame = tk.Frame(root)
entry_frame.pack(pady=5)

name_entry = tk.Entry(entry_frame, width=20)
name_entry.pack(side=tk.LEFT, padx=5)

priority_var = tk.StringVar(value="medium")
priority_menu = tk.OptionMenu(entry_frame, priority_var, "high", "medium", "low")
priority_menu.pack(side=tk.LEFT, padx=5)


def add_task():
    name = name_entry.get().strip()
    if not name:
        return  # ignore empty input

    priority = priority_var.get()
    task = {"name": name, "done": False, "priority": priority}
    tasks.append(task)
    save_tasks()
    refresh_listbox()
    name_entry.delete(0, tk.END)  # clear the box after adding


add_button = tk.Button(entry_frame, text="Add Task", command=add_task)
add_button.pack(side=tk.LEFT, padx=5)

def get_selected_task_index():
    selection = listbox.curselection()
    if not selection:
        return None
    
    position = selection[0]
    text = listbox.get(position)
    num_str = text.split(".")[0]
    task_num = int(num_str)
    
    return task_num - 1

def complete_selected():
    index = get_selected_task_index()
    if index is None:
        return
    tasks[index]["done"] = True
    save_tasks()
    refresh_listbox()


def delete_selected():
    index = get_selected_task_index()
    if index is None:
        return
    tasks.pop(index)
    save_tasks()
    refresh_listbox()

action_frame = tk.Frame(root)
action_frame.pack(pady=10)

complete_button = tk.Button(action_frame, text="Complete", command=complete_selected)
complete_button.pack(side=tk.LEFT, padx=5)

delete_button = tk.Button(action_frame, text="Delete", command=delete_selected)
delete_button.pack(side=tk.LEFT, padx=5)
refresh_listbox()

root.mainloop()