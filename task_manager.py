#Name: Mohammed Kefel
#Student ID: 000826459
#Project: Task manager CLI

import json
import sys
from datetime import datetime

FILENAME = "tasks.json"



# Load tasks from file

def load_tasks():
    try:
        file = open(FILENAME, "r")
        data = json.load(file)
        file.close()
        return data
    except:
        # If file doesn't exist or is broken
        return []



# Save tasks to file

def save_tasks(tasks):
    file = open(FILENAME, "w")
    json.dump(tasks, file, indent=4)
    file.close()



# Add a new task

def add_task(task_text, due_date):
    if task_text == "":
        print("You cannot add an empty task!")
        return

    tasks = load_tasks()

    new_task = {
        "id": len(tasks) + 1,
        "task": task_text,
        "created_at": str(datetime.now()),
        "due_date": due_date,
        "completed": False
    }

    tasks.append(new_task)
    save_tasks(tasks)
    print("Task added successfully!")



# Show all tasks

def list_tasks():
    tasks = load_tasks()

    if len(tasks) == 0:
        print("No tasks available.")
        return

    for task in tasks:
        print("--------------------------------------------------")
        print("ID:", task["id"])
        print("Task:", task["task"])
        print("Created:", task["created_at"])
        print("Due:", task["due_date"])
        print("Completed:", task["completed"])
    print("--------------------------------------------------------")



# Search a task

def search_task(keyword):
    tasks = load_tasks()
    found = False

    for task in tasks:
        if keyword.lower() in task["task"].lower():
            print(task)
            found = True

    if found == False:
        print("No task found with that word.")



# Delete a task

def delete_task(task_id):
    tasks = load_tasks()
    new_tasks = []

    for task in tasks:
        if task["id"] != task_id:
            new_tasks.append(task)

    # Fix task IDs after delete
    for i in range(len(new_tasks)):
        new_tasks[i]["id"] = i + 1

    save_tasks(new_tasks)
    print("Task deleted.")




# Complete a task

def complete_task(task_id):
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True

    save_tasks(tasks)
    print("Task marked as complete.")



# Main Program

if len(sys.argv) < 2:
    print("Please use one of these commands:")
    print("python task_manager.py --add \"Task here\"")
    print("python task_manager.py --list")
    print("python task_manager.py --search \"word\"")
    print("python task_manager.py --delete 1")
    print("python task_manager.py --complete 1")

else:
    command = sys.argv[1]

    if command == "--add":
        task_text =" ".join(sys.argv[2:])

        # default due date
        due = "Not set"

        if "--due" in sys.argv:
            due_index = sys.argv.index("--due")
            due = sys.argv[due_index + 1]

        add_task(task_text, due)

    elif command == "--list":
        list_tasks()

    elif command == "--search":
        search_task(sys.argv[2])

    elif command == "--delete":
        delete_task(int(sys.argv[2]))

    elif command == "--complete":
        complete_task(int(sys.argv[2]))

    else:
        print("Unknown command")
