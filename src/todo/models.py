"""Task data model with validation."""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Literal
from uuid import uuid4


@dataclass
class Task:
    """Represents a single TODO item with metadata and status tracking.

    Attributes:
        id: Unique identifier (UUID)
        title: Task title/name (1-100 characters)
        description: Optional task details (max 500 characters)
        status: Completion status ("pending" or "completed")
        created_at: Task creation timestamp
        updated_at: Last modification timestamp
    """

    title: str
    description: str = ""
    status: Literal["pending", "completed"] = "pending"
    id: str = field(default_factory=lambda: str(uuid4()))
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)

    def __post_init__(self) -> None:
        """Validate task attributes after initialization."""
        self._validate_title()
        self._validate_description()
        self._validate_status()

    def _validate_title(self) -> None:
        """Validate title is non-empty and within length limits."""
        if not self.title or not self.title.strip():
            raise ValueError("Title cannot be empty")
        if len(self.title) > 100:
            raise ValueError("Title must be 100 characters or less")

    def _validate_description(self) -> None:
        """Validate description length."""
        if len(self.description) > 500:
            raise ValueError("Description must be 500 characters or less")

    def _validate_status(self) -> None:
        """Validate status is one of the allowed values."""
        if self.status not in ("pending", "completed"):
            raise ValueError(f"Status must be 'pending' or 'completed', got '{self.status}'")

    def update_timestamp(self) -> None:
        """Refresh the updated_at timestamp."""
        self.updated_at = datetime.now()
