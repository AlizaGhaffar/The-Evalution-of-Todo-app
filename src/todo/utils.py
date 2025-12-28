"""Display formatting and input helper functions."""

from datetime import datetime
from todo.models import Task


def format_timestamp(dt: datetime) -> str:
    """Format datetime as YYYY-MM-DD HH:MM:SS.

    Args:
        dt: Datetime to format

    Returns:
        Formatted timestamp string
    """
    return dt.strftime("%Y-%m-%d %H:%M:%S")


def display_task(task: Task) -> None:
    """Display a single task in formatted multi-line output.

    Args:
        task: Task to display
    """
    status_symbol = "[✓]" if task.status == "completed" else "[○]"
    print(f"ID: {task.id}")
    print(f"{status_symbol} {task.title}")
    if task.description:
        print(f"    Description: {task.description}")
    print(f"    Created: {format_timestamp(task.created_at)}")
    print(f"    Updated: {format_timestamp(task.updated_at)}")
    print("-" * 35)


def display_tasks_list(tasks: list[Task]) -> None:
    """Display a list of tasks.

    Args:
        tasks: List of tasks to display
    """
    if not tasks:
        print("\nNo tasks found. Start by adding a new task!\n")
        return

    print()
    for task in tasks:
        display_task(task)
    print()


def get_input(prompt: str) -> str:
    """Get required input from user.

    Args:
        prompt: Prompt message to display

    Returns:
        User input string
    """
    return input(prompt).strip()


def get_optional_input(prompt: str) -> str:
    """Get optional input from user (can be empty).

    Args:
        prompt: Prompt message to display

    Returns:
        User input string (may be empty)
    """
    return input(prompt).strip()


def confirm_action(prompt: str) -> bool:
    """Ask user for confirmation (yes/no).

    Args:
        prompt: Confirmation prompt message

    Returns:
        True if user confirms, False otherwise
    """
    response = input(prompt + " (y/n): ").strip().lower()
    return response in ("y", "yes")
