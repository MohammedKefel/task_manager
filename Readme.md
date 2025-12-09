
# Python Task Manager (CLI)

This is a beginner-friendly Python command-line task manager.  
It allows users to add, list, search, complete, and delete tasks. All tasks are saved in a JSON file so that data persists between program runs.



## Features
- Add new tasks with timestamps
- Optional due dates for tasks
- List all tasks
- Search tasks by keyword
- Mark tasks as completed
- Delete tasks
- Store data in JSON file



## Commands

# Add a task: 

 python task_manager.py --add "Finish Python assignment" --due 2025-03-15


# List all tasks:  
   
python task_manager.py --list


# Search tasks by keyword:

python task_manager.py --search "Python"


# to mark a task as completed: 

python task_manager.py --complete 1


# to Delete a task: 

python task_manager.py --delete 1


# Notes:  
- Replace "Finish Python assignment" with your task description.  
- Replace "1" with the ID of the task you want to complete or delete.




# This project uses the following Python modules:

- JSON – for reading and writing tasks to a JSON file.  
- sys – for reading command-line arguments.  
- datetime – for storing the creation date and time of each task.  



## Technologies
- Python   
- JSON  
- Command-line interface (CLI)



## How It Works

1. Tasks are stored in a JSON file called "tasks.json".  
2. Each task has:
   - "id" – unique task number  
   - "task" – task description  
   - "created_at" – date and time when the task was added  
   - "due_date" – this is an optional due date  
   - "completed" – True/False status  
3. The program uses "command-line arguments" to operate. No input() is used.  
4. Error handling is implemented to prevent adding empty tasks or crashing if the file is corrupted or missing.



## How to Run

1. Open your Windows Powershell or Command Prompt.  
2. Navigate to the folder containing "task_manager.py":

cd /path/to/your/folder


3. Run commands using Python. Examples:


python task_manager.py --add "Finish Python assignment" --due 2025-03-15
python task_manager.py --add " Buy Fruits"
python task_manager.py --list
python task_manager.py --search "Python"
python task_manager.py --complete 1
python task_manager.py --delete 1

# Notes:  
- Use quotes around tasks that contain more than one word.  
- The program automatically creates "tasks.json" if it does not exist.  
- Task IDs are automatically updated when tasks are added or deleted.


# AI Assistance Disclosure:

I used AI to help with this project. Here is the breakdown:

# What I wrote:
- Overall program logic and flow
- Basic syntax (if/else, loops, print statements)
- Try/except error handling (based on class examples & other online courses)
- Function structure and organization

# AI-Assisted in:
- Fixing bugs and syntax errors
- Command-line argument parsing syntax ("sys.argv")
- Dictionary structure for tasks like using len(tasks) + 1 for auto-incrementing IDs and helping putting it together properly
- ID re-numbering logic after task deletion

I understood the concepts (file I/O, error handling, functions, JSON) from class theory and wrote the initial code myself. AI helped debug issues and fix syntax when my code wouldn't run.

# Reflection Paragraph:
The most challenging part of this project was turning theory into working code. I understood concepts like file I/O, error handling, and command-line arguments from class, but getting the exact Python syntax right was difficult. For example, I knew I needed “sys.argv” for arguments but wasn't sure how to grab specific values from it. I also struggled with the dictionary structure for tasks and the ID re-numbering logic after deleting a task. To help fill in the gaps, I used external resources like Udemy courses and YouTube videos alongside AI assistance to be able to understand how to apply it and fix bugs to be able to run the code properly. The most rewarding part was seeing --list actually display my tasks after fixing multiple errors. This project helped me apply what I learned by combining multiple concepts (functions, JSON, error handling, arguments) into one working program instead of doing small isolated exercises.




# Name: Mohammed Kefel
# Student ID: 000826459
# Project: Task manager CLI
