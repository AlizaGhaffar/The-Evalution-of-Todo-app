"""In-memory task storage."""

from typing import Dict
from todo.models import Task


class InMemoryStorage:
    """Dictionary-based in-memory storage for tasks.

    Provides CRUD operations for Task instances using UUID keys.
    Data persists only during application runtime.
    """

    def __init__(self) -> None:
        """Initialize empty task storage."""
        self._tasks: Dict[str, Task] = {}

    def add(self, task: Task) -> None:
        """Store a new task.

        Args:
            task: Task instance to store

        Raises:
            ValueError: If task with same ID already exists
        """
        if task.id in self._tasks:
            raise ValueError(f"Task with ID {task.id} already exists")
        self._tasks[task.id] = task

    def get(self, task_id: str) -> Task | None:
        """Retrieve task by ID.

        Args:
            task_id: UUID of the task

        Returns:
            Task instance if found, None otherwise
        """
        return self._tasks.get(task_id)

    def get_all(self) -> list[Task]:
        """Retrieve all tasks.

        Returns:
            List of all Task instances (may be empty)
        """
        return list(self._tasks.values())

    def update(self, task: Task) -> None:
        """Update existing task.

        Args:
            task: Task instance with updated data

        Raises:
            KeyError: If task_id not found in storage
        """
        if task.id not in self._tasks:
            raise KeyError(f"Task with ID {task.id} not found")
        self._tasks[task.id] = task

    def delete(self, task_id: str) -> bool:
        """Remove task from storage.

        Args:
            task_id: UUID of the task to delete

        Returns:
            True if task was deleted, False if not found
        """
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def exists(self, task_id: str) -> bool:
        """Check if task ID exists.

        Args:
            task_id: UUID to check

        Returns:
            True if task exists, False otherwise
        """
        return task_id in self._tasks
