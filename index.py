"""
Challenege = Terminal Based Task List Manager

Create a Python Script that lets users manage a to-do list directly from the terminal

Your Program should
1. Allow users to:
 -- Add a task
 -- View all tasks
 -- Mark a task as Completed
 -- Delete a task
 -- Exit the app

2. Save all tasks in a text file named tasks.txt so data persists between run
3. display tasks with an index number and a ✅ if completed

bonus:
-prevenet empty tasks from being added
-validate task numbers before completing/deleting  

for example
your tasks:

Buy Groceries||not_done
Finish Python||done
Read a book || not_done

"""

import os

FILE_NAME = "tasks.txt"

#load all tasks

def load_tasks():
    tasks = []
    if (os.path.exists(FILE_NAME)):
        with open(FILE_NAME,'r',encoding='UTF-8') as file:
            for line in file:
                task,status = line.strip().rsplit("||",1)
                tasks.append({"task":task, "status":status == "done"})
    return tasks

# add tasks into file
def save_tasks(tasks):
    with open(FILE_NAME, 'w', encoding="utf-8") as file:
       for task in tasks:
           status = "done" if task["status"] else "not_done"
           file.write(f"{tasks["task"]}||{status}\n")

# display the tasks

def display_task(tasks):
    if not tasks:
        print(f"No taks found")
    else:
        for index,value in enumerate(tasks,1):
            checkbox = "✅" if(tasks["status"]) else "❌"
            print(f"{index}. [{checkbox}] {tasks["task"]}")
    print()


# update the task

#task list manager

def task_manager():
    tasks = load_tasks()

    while True:
        print("\n-----------Task List Manager -------------")
        print("1. Add task")
        print("2. View tasks")
        print("3. Mark Task as Complete")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("choose an option (1-5)").strip()

