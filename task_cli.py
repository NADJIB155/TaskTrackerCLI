import sys
import json
import os
from datetime import datetime

TASKS_FILE = "tasks.json"

def get_current_time():
    return datetime.now().isoformat()

def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    try:
        with open(TASKS_FILE, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []

def save_tasks(tasks):
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=4)

def add_task(description):
    tasks = load_tasks()
    new_id = 1 if not tasks else max(t.get("id", 0) for t in tasks) + 1
    new_task = {
        "id": new_id,
        "description": description,
        "status": "todo",
        "createdAt": get_current_time(),
        "updatedAt": get_current_time()
    }
    tasks.append(new_task)
    save_tasks(tasks)
    print(f"Task added successfully (ID: {new_id})")

def update_task(task_id, new_description):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["description"] = new_description
            task["updatedAt"] = get_current_time()
            save_tasks(tasks)
            print(f"Task {task_id} updated successfully")
            return
    print(f"Task with ID {task_id} not found")

def delete_task(task_id):
    tasks = load_tasks()
    filtered = [t for t in tasks if t["id"] != task_id]
    if len(filtered) == len(tasks):
        print(f"Task with ID {task_id} not found")
        return
    save_tasks(filtered)
    print(f"Task {task_id} deleted successfully")

def mark_task(task_id, status):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["status"] = status
            task["updatedAt"] = get_current_time()
            save_tasks(tasks)
            print(f"Task {task_id} marked as {status}")
            return
    print(f"Task with ID {task_id} not found")

def list_tasks(status_filter=None):
    tasks = load_tasks()
    if status_filter:
        tasks = [t for t in tasks if t["status"] == status_filter]
    if not tasks:
        print("No tasks found.")
        return
    for task in tasks:
        print(f"[{task['id']}] {task['description']} - {task['status']} (Created: {task['createdAt']})")

def print_help():
    help_text = """Usage:
task-cli add "Task description"
task-cli update <id> "New description"
task-cli delete <id>
task-cli mark-in-progress <id>
task-cli mark-done <id>
task-cli list
task-cli list [todo|in-progress|done]"""
    print(help_text)

def main():
    if len(sys.argv) < 2:
        print_help()
        return

    command = sys.argv[1]

    try:
        if command == "add":
            if len(sys.argv) < 3:
                print("Error: Missing task description")
                return
            add_task(sys.argv[2])
        elif command == "update":
            if len(sys.argv) < 4:
                print("Error: Missing task ID or description")
                return
            update_task(int(sys.argv[2]), sys.argv[3])
        elif command == "delete":
            if len(sys.argv) < 3:
                print("Error: Missing task ID")
                return
            delete_task(int(sys.argv[2]))
        elif command == "mark-in-progress":
            if len(sys.argv) < 3:
                print("Error: Missing task ID")
                return
            mark_task(int(sys.argv[2]), "in-progress")
        elif command == "mark-done":
            if len(sys.argv) < 3:
                print("Error: Missing task ID")
                return
            mark_task(int(sys.argv[2]), "done")
        elif command == "list":
            if len(sys.argv) == 3:
                list_tasks(sys.argv[2])
            else:
                list_tasks()
        else:
            print(f"Unknown command: {command}")
            print_help()
    except ValueError:
        print("Error: Task ID must be an integer.")

if __name__ == "__main__":
    main()
