"""Console menu interface for TODO app."""

from todo.core import TodoService
from todo.storage import InMemoryStorage
from todo.utils import (
    confirm_action,
    display_tasks_list,
    get_input,
    get_optional_input,
)


def show_menu() -> None:
    """Display the main menu."""
    print("\n" + "=" * 25)
    print("=== TODO CONSOLE APP ===")
    print("=" * 25)
    print("1. View All Tasks")
    print("2. Add New Task")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task Complete")
    print("6. Mark Task Pending")
    print("7. Exit")
    print()


def handle_view_all(service: TodoService) -> None:
    """Handle View All Tasks menu option."""
    tasks = service.get_all_tasks()
    display_tasks_list(tasks)


def handle_add_task(service: TodoService) -> None:
    """Handle Add New Task menu option."""
    print("\n--- Add New Task ---")
    try:
        title = get_input("Title: ")
        description = get_optional_input("Description (optional): ")

        task = service.create_task(title=title, description=description)
        print(f"\n✓ Task created successfully!")
        print(f"ID: {task.id}\n")

    except ValueError as e:
        print(f"\n✗ Error: {e}\n")


def handle_update_task(service: TodoService) -> None:
    """Handle Update Task menu option."""
    print("\n--- Update Task ---")
    try:
        task_id = get_input("Task ID: ")

        # Show current task
        current_task = service.get_task(task_id)
        print(f"\nCurrent title: {current_task.title}")
        print(f"Current description: {current_task.description or '(empty)'}")

        # Get new values
        print("\nEnter new values (press Enter to keep current):")
        new_title = get_optional_input("New title: ")
        new_description = get_optional_input("New description: ")

        # Update only if new values provided
        title_to_update = new_title if new_title else None
        desc_to_update = new_description if new_description else None

        if title_to_update or desc_to_update is not None:
            service.update_task(
                task_id, title=title_to_update, description=desc_to_update
            )
            print("\n✓ Task updated successfully!\n")
        else:
            print("\n⚠ No changes made.\n")

    except ValueError as e:
        print(f"\n✗ Error: {e}\n")


def handle_delete_task(service: TodoService) -> None:
    """Handle Delete Task menu option."""
    print("\n--- Delete Task ---")
    try:
        task_id = get_input("Task ID: ")

        # Show task before deletion
        task = service.get_task(task_id)
        print(f"\nTask to delete: {task.title}")

        if confirm_action("Are you sure you want to delete this task?"):
            if service.delete_task(task_id):
                print("\n✓ Task deleted successfully!\n")
            else:
                print("\n✗ Task not found.\n")
        else:
            print("\n⚠ Deletion cancelled.\n")

    except ValueError as e:
        print(f"\n✗ Error: {e}\n")


def handle_mark_complete(service: TodoService) -> None:
    """Handle Mark Task Complete menu option."""
    print("\n--- Mark Task Complete ---")
    try:
        task_id = get_input("Task ID: ")
        service.mark_complete(task_id)
        print("\n✓ Task marked as completed!\n")

    except ValueError as e:
        print(f"\n✗ Error: {e}\n")


def handle_mark_pending(service: TodoService) -> None:
    """Handle Mark Task Pending menu option."""
    print("\n--- Mark Task Pending ---")
    try:
        task_id = get_input("Task ID: ")
        service.mark_pending(task_id)
        print("\n✓ Task marked as pending!\n")

    except ValueError as e:
        print(f"\n✗ Error: {e}\n")


def main() -> None:
    """Main application entry point."""
    # Initialize storage and service
    storage = InMemoryStorage()
    service = TodoService(storage)

    print("\n🎯 Welcome to TODO Console App!")
    print("In-memory storage - all data will be lost on exit.\n")

    # Main menu loop
    while True:
        show_menu()

        try:
            choice = get_input("Enter choice [1-7]: ")

            match choice:
                case "1":
                    handle_view_all(service)
                case "2":
                    handle_add_task(service)
                case "3":
                    handle_update_task(service)
                case "4":
                    handle_delete_task(service)
                case "5":
                    handle_mark_complete(service)
                case "6":
                    handle_mark_pending(service)
                case "7":
                    print("\n👋 Goodbye! All data has been cleared.\n")
                    break
                case _:
                    print("\n✗ Invalid choice. Please enter 1-7.\n")

        except KeyboardInterrupt:
            print("\n\n👋 Goodbye! All data has been cleared.\n")
            break
        except Exception as e:
            print(f"\n✗ Unexpected error: {e}\n")


if __name__ == "__main__":
    main()
