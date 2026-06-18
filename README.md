# CLI Project Management Tool

A python-based command-line interface for managing users, projects, and tasks with local JSON storage.

## Features

- **User Management**: Create and list users.
- **Project Tracking**: Define projects for specific users with due dates and descriptions.
- **Task Management**: Assign tasks to projects, assign users to tasks, and complete tasks.
- **Data Persistence**: Data is automatically saved to and loaded from JSON files.

## Setup Instructions

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the application using Python:
   ```bash
   python main.py [command] [options]
   ```

## CLI Commands

### Manage Users

* **Create a user:**
  ```bash
  python main.py add-user --name "Alvins" --email "alvins@gmail.com"
  ```

* **List all users:**
  ```bash
  python main.py list-users
  ```

### Manage Projects

* **Create a project for a user (by name or ID):**
  ```bash
  python main.py add-project --user "Alvins" --title "Wantam" --description "Management tool" --due-date "2026-06-30"
  ```

* **List all projects or filter by owner:**
  ```bash
  python main.py list-projects [--user "Alvins"]
  ```

### Manage Tasks

* **Create a task under a project:**
  ```bash
  python main.py add-task --project "Wantam" --title "dethrone" [--assigned-to "Alvins"]
  ```

* **List all tasks or filter by project:**
  ```bash
  python main.py list-tasks [--project "Wantam"]
  ```

* **Mark task as complete by ID:**
  ```bash
  python main.py complete-task --id 1
  ```

## Run Tests

To run the unit tests:
```bash
python -m unittest test_project.py
```