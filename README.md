 https://roadmap.sh/projects/task-tracker
 # Task Tracker CLI

A simple command-line interface (CLI) application to track what you need to do, what you have done, and what you are currently working on. Built entirely with Python's standard library.

## Getting Started

Make sure you have Python 3 installed on your system.

1. Clone or download the repository.
2. Navigate to the project directory:
   ```bash
   cd taskclipythontraining
   ```
3. Ensure the wrapper script is executable:
   ```bash
   chmod +x task-cli
   ```

## Usage

You can use the `task-cli` command to manage your tasks. Tasks are automatically saved to a `tasks.json` file in the current directory.

### Adding a new task
```bash
./task-cli add "Buy groceries"
```

### Updating a task
You can update the description of a task by providing its ID and the new description.
```bash
./task-cli update 1 "Buy groceries and cook dinner"
```

### Deleting a task
```bash
./task-cli delete 1
```

### Changing Task Status
You can mark tasks as in-progress or done:
```bash
./task-cli mark-in-progress 1
./task-cli mark-done 1
```

### Listing Tasks
List all tasks:
```bash
./task-cli list
```

List tasks by specific status:
```bash
./task-cli list done
./task-cli list todo
./task-cli list in-progress
```

## Data Storage
Tasks are stored locally in a `tasks.json` file, which is created automatically when you add your first task. Each task contains an ID, description, status, createdAt, and updatedAt timestamp.
