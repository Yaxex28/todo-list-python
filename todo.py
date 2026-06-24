import json
import os
TASKS_FILE = "tasks.json"
def save_tasks():
    with open(TASKS_FILE, "w") as f :
        json.dump(tasks, f, indent=2)
def load_tasks():
    global tasks 
    try:
        with open(TASKS_FILE, "r") as f :
            tasks = json.load(f)
    except FileNotFoundError:
        tasks= []              
tasks=[]
# adding task to to-do list
def add_task(name):
    priority = input("priority (high/medium/low): ").lower()
    if priority not in ("high","medium","low"):
        priority = "medium"    
    
    task = {"name": name , "done": False, "priority":priority }
    tasks.append(task)
    print(f"Added : {name}\nPriority : {priority}")
    save_tasks()

# display to-do list tasks    
def view_tasks():
    if not tasks :
        print("No tasks yet!")
        return
    
    priority_order = {"high": 0, "medium": 1, "low": 2}

    numbered_tasks = list(enumerate(tasks, start=1))
    sorted_tasks = sorted(
        numbered_tasks,
        key=lambda pair: (pair[1]["done"], priority_order.get(pair[1].get("priority", "medium"), 1))
    )
    for index, task in sorted_tasks:
        status = "✔️" if task["done"] else " "
        priority = task.get("priority","medium")
        print(f"{index}. [{status}]({priority}) {task['name']}")
    


#  mark as done
def complete_task(task_number):
    index = task_number - 1 # convert human friend number to list index
    if index < 0 or index >= len(tasks):
        print("invalid task number!")
        return
    tasks[index]["done"]= True
    print(f"Marked as done: {tasks[index]['name']}")
    save_tasks()


# deleting a task
def delete_task(task_number):
    index = task_number - 1 # convert human friend number to list index
    if index < 0 or index >= len(tasks):
        print("invalid task number!")
        return
    removed = tasks.pop(index)
    print(f"Deleted: {removed['name']} ")
    save_tasks()

def delete_all():
    tasks.clear()
    print("All tasks Deleted.")
    save_tasks()
    
def main():
    while True :
        print("\n ----TO-DO LIST----")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Delete All Task")
        print("6. Quit")

        choice = input("Choose an Option : ")    
        if choice == "1" :
            name = input("Task Name: ")
            add_task(name)
        elif choice =="2" :
            view_tasks()
        elif choice == "3" : 
            view_tasks()
            try:
               num = int(input("Task Number to Complete: "))
               complete_task(num)
            except ValueError:
                print("Please enter valid numbler.")   
        elif choice == "4":
            view_tasks()
            try:
              num = int(input("Task Number to Delete: "))
              delete_task(num)
            except ValueError:
                print("Please enter valid numbler.")   
        elif choice == "5":
            sure = input("Are you sure ? y/n  : ")
            if sure == "y":
                delete_all()
            else:    
                pass
            

        elif choice == "6" :
            print("GoodBye!!!")
            break
        else :
            print("Invalid Option, Try again.")
load_tasks()
main()                
                        