import sys
import argparse
import logging
from tabulate import tabulate
from rich.console import Console

from models.user import User
from models.project import Project
from models.task import Task
from utils.storage import load_data, save_data

# Set up logging for the CLI entry point
logger = logging.getLogger(__name__)
console = Console()

def resolve_user(identifier):
    """Resolve user from ID or name."""
    if not identifier:
        return None
    # Try by ID first
    if identifier.isdigit():
        user = User.find_by_id(int(identifier))
        if user:
            return user
    # Try by name
    return User.find_by_name(identifier)

def resolve_project(identifier):
    """Resolve project from ID or title."""
    if not identifier:
        return None
    # Try by ID first
    if identifier.isdigit():
        proj = Project.find_by_id(int(identifier))
        if proj:
            return proj
    # Try by title
    return Project.find_by_title(identifier)

def cmd_add_user(args):
    load_data()
    # Check if user with this name already exists
    if User.find_by_name(args.name):
        logger.warning(f"Add User failed: User '{args.name}' already exists.")
        console.print(f"[bold red]Error:[/bold red] User '{args.name}' already exists.")
        sys.exit(1)
    
    try:
        user = User(name=args.name, email=args.email or "")
        save_data()
        logger.info(f"Successfully created user '{user.name}' (ID: {user.id})")
        console.print(f"[bold green]Success:[/bold green] Created user '{user.name}' (ID: {user.id}).")
    except ValueError as e:
        logger.error(f"Failed to create user: {e}")
        console.print(f"[bold red]Error:[/bold red] {e}")
        sys.exit(1)

def cmd_list_users(args):
    load_data()
    users = User.get_all()
    if not users:
        console.print("[yellow]No users found.[/yellow]")
        return
    
    table = [[u.id, u.name, u.email or "-"] for u in users]
    print(tabulate(table, headers=["ID", "Name", "Email"], tablefmt="grid"))

def cmd_add_project(args):
    load_data()
    user = resolve_user(args.user)
    if not user:
        logger.warning(f"Add Project failed: User '{args.user}' not found.")
        console.print(f"[bold red]Error:[/bold red] User '{args.user}' not found.")
        sys.exit(1)

    try:
        project = Project(
            user_id=user.id,
            title=args.title,
            description=args.description or "",
            due_date=args.due_date or ""
        )
        save_data()
        logger.info(f"Successfully created project '{project.title}' (ID: {project.id}) for user '{user.name}'")
        console.print(f"[bold green]Success:[/bold green] Created project '{project.title}' (ID: {project.id}) for user '{user.name}'.")
    except ValueError as e:
        logger.error(f"Failed to create project: {e}")
        console.print(f"[bold red]Error:[/bold red] {e}")
        sys.exit(1)

def cmd_list_projects(args):
    load_data()
    projects = Project.get_all()
    
    if args.user:
        user = resolve_user(args.user)
        if not user:
            logger.warning(f"List Projects failed: User '{args.user}' not found.")
            console.print(f"[bold red]Error:[/bold red] User '{args.user}' not found.")
            sys.exit(1)
        projects = Project.find_by_user(user.id)

    if not projects:
        console.print("[yellow]No projects found.[/yellow]")
        return

    table = []
    for p in projects:
        owner = User.find_by_id(p.user_id)
        owner_name = owner.name if owner else f"Unknown ({p.user_id})"
        table.append([p.id, p.title, owner_name, p.description or "-", p.due_date or "-"])
    
    print(tabulate(table, headers=["ID", "Title", "Owner", "Description", "Due Date"], tablefmt="grid"))

def cmd_add_task(args):
    load_data()
    project = resolve_project(args.project)
    if not project:
        logger.warning(f"Add Task failed: Project '{args.project}' not found.")
        console.print(f"[bold red]Error:[/bold red] Project '{args.project}' not found.")
        sys.exit(1)

    assigned_user = None
    if args.assigned_to:
        assigned_user = resolve_user(args.assigned_to)
        if not assigned_user:
            logger.warning(f"Add Task failed: User '{args.assigned_to}' not found.")
            console.print(f"[bold red]Error:[/bold red] User '{args.assigned_to}' not found.")
            sys.exit(1)

    try:
        task = Task(
            project_id=project.id,
            title=args.title,
            assigned_to=assigned_user.id if assigned_user else None
        )
        save_data()
        assignee_name = assigned_user.name if assigned_user else "Unassigned"
        logger.info(f"Successfully created task '{task.title}' (ID: {task.id}) under project '{project.title}'")
        console.print(f"[bold green]Success:[/bold green] Created task '{task.title}' (ID: {task.id}) under project '{project.title}' (Assigned: {assignee_name}).")
    except ValueError as e:
        logger.error(f"Failed to create task: {e}")
        console.print(f"[bold red]Error:[/bold red] {e}")
        sys.exit(1)

def cmd_list_tasks(args):
    load_data()
    tasks = Task.get_all()

    if args.project:
        project = resolve_project(args.project)
        if not project:
            logger.warning(f"List Tasks failed: Project '{args.project}' not found.")
            console.print(f"[bold red]Error:[/bold red] Project '{args.project}' not found.")
            sys.exit(1)
        tasks = Task.find_by_project(project.id)

    if not tasks:
        console.print("[yellow]No tasks found.[/yellow]")
        return

    table = []
    for t in tasks:
        proj = Project.find_by_id(t.project_id)
        proj_title = proj.title if proj else f"Unknown ({t.project_id})"
        
        assignee_name = "-"
        if t.assigned_to:
            user = User.find_by_id(t.assigned_to)
            assignee_name = user.name if user else f"Unknown ({t.assigned_to})"

        table.append([t.id, proj_title, t.title, t.status, assignee_name])

    print(tabulate(table, headers=["ID", "Project", "Title", "Status", "Assigned To"], tablefmt="grid"))

def cmd_complete_task(args):
    load_data()
    task = Task.find_by_id(args.id)
    if not task:
        logger.warning(f"Complete Task failed: Task ID {args.id} not found.")
        console.print(f"[bold red]Error:[/bold red] Task ID {args.id} not found.")
        sys.exit(1)

    try:
        task.status = "Complete"
        save_data()
        logger.info(f"Successfully completed task ID {task.id} ('{task.title}')")
        console.print(f"[bold green]Success:[/bold green] Marked task ID {task.id} ('{task.title}') as Complete.")
    except ValueError as e:
        logger.error(f"Failed to complete task: {e}")
        console.print(f"[bold red]Error:[/bold red] {e}")
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(description="CLI Project Management Tool")
    subparsers = parser.add_subparsers(dest="command", required=True, help="Subcommands")

    # add-user
    parser_add_user = subparsers.add_parser("add-user", help="Create a new user")
    parser_add_user.add_argument("--name", required=True, help="Name of the user")
    parser_add_user.add_argument("--email", help="Email of the user")
    parser_add_user.set_defaults(func=cmd_add_user)

    # list-users
    parser_list_users = subparsers.add_parser("list-users", help="List all users")
    parser_list_users.set_defaults(func=cmd_list_users)

    # add-project
    parser_add_project = subparsers.add_parser("add-project", help="Create a new project")
    parser_add_project.add_argument("--user", required=True, help="Name or ID of the project owner")
    parser_add_project.add_argument("--title", required=True, help="Title of the project")
    parser_add_project.add_argument("--description", help="Description of the project")
    parser_add_project.add_argument("--due-date", help="Due date (YYYY-MM-DD)")
    parser_add_project.set_defaults(func=cmd_add_project)

    # list-projects
    parser_list_projects = subparsers.add_parser("list-projects", help="List projects")
    parser_list_projects.add_argument("--user", help="Filter projects by user name or ID")
    parser_list_projects.set_defaults(func=cmd_list_projects)

    # add-task
    parser_add_task = subparsers.add_parser("add-task", help="Create a new task under a project")
    parser_add_task.add_argument("--project", required=True, help="Title or ID of the project")
    parser_add_task.add_argument("--title", required=True, help="Title of the task")
    parser_add_task.add_argument("--assigned-to", help="Name or ID of the user assigned to the task")
    parser_add_task.set_defaults(func=cmd_add_task)

    # list-tasks
    parser_list_tasks = subparsers.add_parser("list-tasks", help="List tasks")
    parser_list_tasks.add_argument("--project", help="Filter tasks by project title or ID")
    parser_list_tasks.set_defaults(func=cmd_list_tasks)

    # complete-task
    parser_complete_task = subparsers.add_parser("complete-task", help="Mark a task as complete")
    parser_complete_task.add_argument("--id", type=int, required=True, help="ID of the task to complete")
    parser_complete_task.set_defaults(func=cmd_complete_task)

    args = parser.parse_args()
    args.func(args)

if __name__ == "__main__":
    main()
