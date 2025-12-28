"""Business logic for task operations."""

from todo.models import Task
from todo.storage import InMemoryStorage


class TodoService:
    """Service layer for task management operations.

    Handles business logic, validation, and coordinates between
    storage layer and user interface.
    """

    def __init__(self, storage: InMemoryStorage) -> None:
        """Initialize service with storage backend.

        Args:
            storage: InMemoryStorage instance
        """
        self._storage = storage

    def create_task(self, title: str, description: str = "") -> Task:
        """Create and store a new task.

        Args:
            title: Task title (1-100 characters)
            description: Optional task description (max 500 characters)

        Returns:
            Newly created Task instance

        Raises:
            ValueError: If validation fails
        """
        # Task __post_init__ will validate title and description
        task = Task(title=title, description=description)
        self._storage.add(task)
        return task

    def get_task(self, task_id: str) -> Task:
        """Retrieve task by ID.

        Args:
            task_id: UUID of the task

        Returns:
            Task instance

        Raises:
            ValueError: If task not found
        """
        task = self._storage.get(task_id)
        if task is None:
            raise ValueError("Task not found")
        return task

    def get_all_tasks(self) -> list[Task]:
        """Retrieve all tasks.

        Returns:
            List of Task instances (may be empty)
        """
        return self._storage.get_all()

    def update_task(
        self, task_id: str, title: str | None = None, description: str | None = None
    ) -> Task:
        """Update task title and/or description.

        Args:
            task_id: UUID of the task to update
            title: New title (if provided)
            description: New description (if provided)

        Returns:
            Updated Task instance

        Raises:
            ValueError: If validation fails or task not found
        """
        task = self.get_task(task_id)

        # Update fields if provided
        if title is not None:
            task.title = title
        if description is not None:
            task.description = description

        # Validate updated task
        task._validate_title()
        task._validate_description()

        # Update timestamp and save
        task.update_timestamp()
        self._storage.update(task)
        return task

    def delete_task(self, task_id: str) -> bool:
        """Delete task by ID.

        Args:
            task_id: UUID of the task to delete

        Returns:
            True if deleted, False if not found
        """
        return self._storage.delete(task_id)

    def mark_complete(self, task_id: str) -> Task:
        """Change task status to 'completed'.

        Args:
            task_id: UUID of the task

        Returns:
            Updated Task instance

        Raises:
            ValueError: If task not found
        """
        task = self.get_task(task_id)
        task.status = "completed"
        task.update_timestamp()
        self._storage.update(task)
        return task

    def mark_pending(self, task_id: str) -> Task:
        """Change task status to 'pending'.

        Args:
            task_id: UUID of the task

        Returns:
            Updated Task instance

        Raises:
            ValueError: If task not found
        """
        task = self.get_task(task_id)
        task.status = "pending"
        task.update_timestamp()
        self._storage.update(task)
        return task
