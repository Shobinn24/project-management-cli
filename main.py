"""
Project Management CLI Tool
A command-line application for managing users, projects, and tasks.
"""
import argparse
import sys
from rich.console import Console
from rich.table import Table
from rich import box
from models import User, Project, Task
from utils import FileManager, validate_email, validate_date

console = Console()


def display_users():
    """Display all users in a formatted table."""
    users = User.get_all()
    
    if not users:
        console.print("[yellow]No users found.[/yellow]")
        return
    
    table = Table(title="👥 All Users", box=box.ROUNDED)
    table.add_column("ID", style="cyan", justify="center")
    table.add_column("Name", style="green")
    table.add_column("Email", style="blue")
    table.add_column("Projects", justify="center")
    
    for user in users:
        table.add_row(
            str(user.id),
            user.name,
            user.email,
            str(len(user.projects))
        )
    
    console.print(table)


def display_projects(user_name=None):
    """
    Display projects in a formatted table.
    
    Args:
        user_name: Filter projects by user name (optional)
    """
    if user_name:
        user = User.get_by_name(user_name)
        if not user:
            console.print(f"[red]❌ User '{user_name}' not found.[/red]")
            return
        projects = user.projects
        title = f"📋 Projects for {user.name}"
    else:
        projects = Project.get_all()
        title = "📋 All Projects"
    
    if not projects:
        console.print("[yellow]No projects found.[/yellow]")
        return
    
    table = Table(title=title, box=box.ROUNDED)
    table.add_column("ID", style="cyan", justify="center")
    table.add_column("Title", style="green")
    table.add_column("Owner", style="blue")
    table.add_column("Tasks", justify="center")
    table.add_column("Status", style="magenta")
    table.add_column("Due Date", style="yellow")
    
    for project in projects:
        owner_name = project.owner.name if project.owner else "N/A"
        completion = f"{len([t for t in project.tasks if t.status == 'completed'])}/{len(project.tasks)}"
        
        table.add_row(
            str(project.id),
            project.title,
            owner_name,
            completion,
            project.status,
            project.due_date or "N/A"
        )
    
    console.print(table)


def display_tasks(project_title=None):
    """
    Display tasks in a formatted table.
    
    Args:
        project_title: Filter tasks by project title (optional)
    """
    if project_title:
        project = Project.get_by_title(project_title)
        if not project:
            console.print(f"[red]❌ Project '{project_title}' not found.[/red]")
            return
        tasks = project.tasks
        title = f"✅ Tasks for '{project.title}'"
    else:
        tasks = Task.get_all()
        title = "✅ All Tasks"
    
    if not tasks:
        console.print("[yellow]No tasks found.[/yellow]")
        return
    
    table = Table(title=title, box=box.ROUNDED)
    table.add_column("ID", style="cyan", justify="center")
    table.add_column("Title", style="green")
    table.add_column("Status", style="magenta")
    table.add_column("Assigned To", style="blue")
    table.add_column("Project", style="yellow")
    
    for task in tasks:
        assignee = task.assigned_to.name if task.assigned_to else "Unassigned"
        project_name = task.project.title if task.project else "N/A"
        
        # Color code status
        status_color = {
            "pending": "[yellow]pending[/yellow]",
            "in_progress": "[blue]in_progress[/blue]",
            "completed": "[green]completed[/green]"
        }
        
        table.add_row(
            str(task.id),
            task.title,
            status_color.get(task.status, task.status),
            assignee,
            project_name
        )
    
    console.print(table)


def add_user(args):
    """
    Add a new user.
    
    Args:
        args: Parsed command-line arguments
    """
    try:
        if not validate_email(args.email):
            console.print("[red]❌ Invalid email format.[/red]")
            return
        
        # Check if user already exists
        if User.get_by_name(args.name):
            console.print(f"[yellow]⚠️  User '{args.name}' already exists.[/yellow]")
            return
        
        user = User(args.name, args.email)
        FileManager.save_all()
        console.print(f"[green]✅ User '{user.name}' created successfully! (ID: {user.id})[/green]")
        
    except ValueError as e:
        console.print(f"[red]❌ Error: {e}[/red]")
    except Exception as e:
        console.print(f"[red]❌ Unexpected error: {e}[/red]")


def add_project(args):
    """
    Add a new project.
    
    Args:
        args: Parsed command-line arguments
    """
    try:
        # Find user
        user = User.get_by_name(args.user)
        if not user:
            console.print(f"[red]❌ User '{args.user}' not found.[/red]")
            console.print("[yellow]💡 Tip: Use 'list-users' to see all users.[/yellow]")
            return
        
        # Validate due date if provided
        if args.due_date and not validate_date(args.due_date):
            console.print("[red]❌ Invalid date format. Use YYYY-MM-DD.[/red]")
            return
        
        # Check if project already exists
        if Project.get_by_title(args.title):
            console.print(f"[yellow]⚠️  Project '{args.title}' already exists.[/yellow]")
            return
        
        description = args.description or ""
        project = Project(args.title, description, args.due_date, user)
        FileManager.save_all()
        console.print(f"[green]✅ Project '{project.title}' created for {user.name}! (ID: {project.id})[/green]")
        
    except ValueError as e:
        console.print(f"[red]❌ Error: {e}[/red]")
    except Exception as e:
        console.print(f"[red]❌ Unexpected error: {e}[/red]")


def add_task(args):
    """
    Add a new task to a project.
    
    Args:
        args: Parsed command-line arguments
    """
    try:
        # Find project
        project = Project.get_by_title(args.project)
        if not project:
            console.print(f"[red]❌ Project '{args.project}' not found.[/red]")
            console.print("[yellow]💡 Tip: Use 'list-projects' to see all projects.[/yellow]")
            return
        
        # Find assigned user if provided
        assigned_user = None
        if args.assigned_to:
            assigned_user = User.get_by_name(args.assigned_to)
            if not assigned_user:
                console.print(f"[red]❌ User '{args.assigned_to}' not found.[/red]")
                return
        
        # Create task
        task = Task(args.title, "pending", assigned_user, project)
        FileManager.save_all()
        
        assignee_info = f" assigned to {assigned_user.name}" if assigned_user else ""
        console.print(f"[green]✅ Task '{task.title}' added to '{project.title}'{assignee_info}! (ID: {task.id})[/green]")
        
    except ValueError as e:
        console.print(f"[red]❌ Error: {e}[/red]")
    except Exception as e:
        console.print(f"[red]❌ Unexpected error: {e}[/red]")


def complete_task(args):
    """
    Mark a task as completed.
    
    Args:
        args: Parsed command-line arguments
    """
    try:
        task = Task.get_by_title(args.title)
        if not task:
            console.print(f"[red]❌ Task '{args.title}' not found.[/red]")
            console.print("[yellow]💡 Tip: Use 'list-tasks' to see all tasks.[/yellow]")
            return
        
        if task.status == "completed":
            console.print(f"[yellow]⚠️  Task '{task.title}' is already completed.[/yellow]")
            return
        
        task.complete()
        FileManager.save_all()
        console.print(f"[green]✅ Task '{task.title}' marked as completed![/green]")
        
    except Exception as e:
        console.print(f"[red]❌ Error: {e}[/red]")


def start_task(args):
    """
    Mark a task as in progress.
    
    Args:
        args: Parsed command-line arguments
    """
    try:
        task = Task.get_by_title(args.title)
        if not task:
            console.print(f"[red]❌ Task '{args.title}' not found.[/red]")
            return
        
        task.start()
        FileManager.save_all()
        console.print(f"[green]🚀 Task '{task.title}' is now in progress![/green]")
        
    except Exception as e:
        console.print(f"[red]❌ Error: {e}[/red]")


def list_users(args):
    """Display all users."""
    display_users()


def list_projects(args):
    """Display projects, optionally filtered by user."""
    display_projects(args.user if hasattr(args, 'user') and args.user else None)


def list_tasks(args):
    """Display tasks, optionally filtered by project."""
    display_tasks(args.project if hasattr(args, 'project') and args.project else None)


def show_project_details(args):
    """
    Show detailed information about a project.
    
    Args:
        args: Parsed command-line arguments
    """
    project = Project.get_by_title(args.title)
    if not project:
        console.print(f"[red]❌ Project '{args.title}' not found.[/red]")
        return
    
    console.print(f"\n[bold cyan]📋 Project Details[/bold cyan]")
    console.print(f"[green]Title:[/green] {project.title}")
    console.print(f"[green]ID:[/green] {project.id}")
    console.print(f"[green]Owner:[/green] {project.owner.name if project.owner else 'N/A'}")
    console.print(f"[green]Status:[/green] {project.status}")
    console.print(f"[green]Description:[/green] {project.description or 'No description'}")
    console.print(f"[green]Due Date:[/green] {project.due_date or 'Not set'}")
    console.print(f"[green]Completion:[/green] {project.get_completion_percentage():.1f}%")
    console.print(f"[green]Total Tasks:[/green] {len(project.tasks)}")
    
    if project.tasks:
        console.print(f"\n[bold]Tasks:[/bold]")
        display_tasks(args.title)


def add_contributor(args):
    """
    Add a contributor to a project.
    
    Args:
        args: Parsed command-line arguments
    """
    try:
        project = Project.get_by_title(args.project)
        if not project:
            console.print(f"[red]❌ Project '{args.project}' not found.[/red]")
            return
        
        user = User.get_by_name(args.user)
        if not user:
            console.print(f"[red]❌ User '{args.user}' not found.[/red]")
            return
        
        project.add_contributor(user)
        FileManager.save_all()
        console.print(f"[green]✅ {user.name} added as contributor to '{project.title}'![/green]")
        
    except Exception as e:
        console.print(f"[red]❌ Error: {e}[/red]")


def update_task_status(args):
    """
    Update a task's status.
    
    Args:
        args: Parsed command-line arguments
    """
    try:
        task = Task.get_by_title(args.title)
        if not task:
            console.print(f"[red]❌ Task '{args.title}' not found.[/red]")
            return
        
        valid_statuses = ["pending", "in_progress", "completed"]
        if args.status not in valid_statuses:
            console.print(f"[red]❌ Invalid status. Must be one of: {', '.join(valid_statuses)}[/red]")
            return
        
        task.status = args.status
        FileManager.save_all()
        console.print(f"[green]✅ Task '{task.title}' status updated to '{args.status}'![/green]")
        
    except Exception as e:
        console.print(f"[red]❌ Error: {e}[/red]")


def search_projects(args):
    """
    Search for projects by keyword.
    
    Args:
        args: Parsed command-line arguments
    """
    keyword = args.keyword.lower()
    projects = Project.get_all()
    
    matches = [
        p for p in projects 
        if keyword in p.title.lower() or keyword in p.description.lower()
    ]
    
    if not matches:
        console.print(f"[yellow]No projects found matching '{args.keyword}'.[/yellow]")
        return
    
    table = Table(title=f"🔍 Search Results for '{args.keyword}'", box=box.ROUNDED)
    table.add_column("ID", style="cyan", justify="center")
    table.add_column("Title", style="green")
    table.add_column("Owner", style="blue")
    table.add_column("Status", style="magenta")
    
    for project in matches:
        owner_name = project.owner.name if project.owner else "N/A"
        table.add_row(
            str(project.id),
            project.title,
            owner_name,
            project.status
        )
    
    console.print(table)


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="🚀 Project Management CLI Tool",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py add-user --name "Alex" --email "alex@example.com"
  python main.py add-project --user "Alex" --title "CLI Tool" --description "Build a CLI"
  python main.py add-task --project "CLI Tool" --title "Write tests"
  python main.py complete-task --title "Write tests"
  python main.py list-projects --user "Alex"
        """
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # Add user command
    add_user_parser = subparsers.add_parser("add-user", help="Add a new user")
    add_user_parser.add_argument("--name", required=True, help="User's full name")
    add_user_parser.add_argument("--email", required=True, help="User's email address")
    add_user_parser.set_defaults(func=add_user)
    
    # Add project command
    add_project_parser = subparsers.add_parser("add-project", help="Add a new project")
    add_project_parser.add_argument("--user", required=True, help="Project owner's name")
    add_project_parser.add_argument("--title", required=True, help="Project title")
    add_project_parser.add_argument("--description", help="Project description")
    add_project_parser.add_argument("--due-date", help="Due date (YYYY-MM-DD)")
    add_project_parser.set_defaults(func=add_project)
    
    # Add task command
    add_task_parser = subparsers.add_parser("add-task", help="Add a new task to a project")
    add_task_parser.add_argument("--project", required=True, help="Project title")
    add_task_parser.add_argument("--title", required=True, help="Task title")
    add_task_parser.add_argument("--assigned-to", help="Assign to user (optional)")
    add_task_parser.set_defaults(func=add_task)
    
    # Complete task command
    complete_task_parser = subparsers.add_parser("complete-task", help="Mark a task as completed")
    complete_task_parser.add_argument("--title", required=True, help="Task title")
    complete_task_parser.set_defaults(func=complete_task)
    
    # Start task command
    start_task_parser = subparsers.add_parser("start-task", help="Mark a task as in progress")
    start_task_parser.add_argument("--title", required=True, help="Task title")
    start_task_parser.set_defaults(func=start_task)
    
    # Update task status command
    update_status_parser = subparsers.add_parser("update-task-status", help="Update a task's status")
    update_status_parser.add_argument("--title", required=True, help="Task title")
    update_status_parser.add_argument("--status", required=True, choices=["pending", "in_progress", "completed"], help="New status")
    update_status_parser.set_defaults(func=update_task_status)
    
    # List users command
    list_users_parser = subparsers.add_parser("list-users", help="List all users")
    list_users_parser.set_defaults(func=list_users)
    
    # List projects command
    list_projects_parser = subparsers.add_parser("list-projects", help="List all projects")
    list_projects_parser.add_argument("--user", help="Filter by user name")
    list_projects_parser.set_defaults(func=list_projects)
    
    # List tasks command
    list_tasks_parser = subparsers.add_parser("list-tasks", help="List all tasks")
    list_tasks_parser.add_argument("--project", help="Filter by project title")
    list_tasks_parser.set_defaults(func=list_tasks)
    
    # Show project details command
    show_project_parser = subparsers.add_parser("show-project", help="Show detailed project information")
    show_project_parser.add_argument("--title", required=True, help="Project title")
    show_project_parser.set_defaults(func=show_project_details)
    
    # Add contributor command
    add_contributor_parser = subparsers.add_parser("add-contributor", help="Add a contributor to a project")
    add_contributor_parser.add_argument("--project", required=True, help="Project title")
    add_contributor_parser.add_argument("--user", required=True, help="User name")
    add_contributor_parser.set_defaults(func=add_contributor)
    
    # Search projects command
    search_parser = subparsers.add_parser("search-projects", help="Search for projects by keyword")
    search_parser.add_argument("--keyword", required=True, help="Search keyword")
    search_parser.set_defaults(func=search_projects)
    
    # Parse arguments
    args = parser.parse_args()
    
    # Load existing data
    FileManager.load_all()
    
    # Execute command
    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()