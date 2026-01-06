"""
Todo data model for the In-Memory Console-Based Todo Application.

This module defines the Todo class that represents a single todo item
with an ID, title, and completion status.
"""


class Todo:
    """
    Represents a single todo item with an ID, title, and completion status.

    Attributes:
        id (int): Unique identifier for the todo item
        title (str): The title/description of the todo item
        completed (bool): Completion status of the todo item
    """

    def __init__(self, id: int, title: str, completed: bool = False):
        """
        Initialize a Todo instance.

        Args:
            id (int): Unique identifier for the todo item
            title (str): The title/description of the todo item
            completed (bool): Completion status of the todo item (default: False)

        Raises:
            ValueError: If title is empty or contains only whitespace
        """
        self.id = id
        self.title = self._validate_title(title)
        self.completed = completed

    def _validate_title(self, title: str) -> str:
        """
        Validate that the title is not empty or contains only whitespace.

        Args:
            title (str): The title to validate

        Returns:
            str: The validated title

        Raises:
            ValueError: If title is empty or contains only whitespace
        """
        if not title or not title.strip():
            raise ValueError("Todo title cannot be empty or contain only whitespace")
        return title.strip()

    def mark_completed(self):
        """Mark the todo as completed."""
        self.completed = True

    def mark_pending(self):
        """Mark the todo as pending."""
        self.completed = False

    def __str__(self):
        """Return a string representation of the todo."""
        status = "X" if self.completed else "O"
        return f"[{status}] {self.id}: {self.title}"

    def __repr__(self):
        """Return a detailed string representation of the todo."""
        return f"Todo(id={self.id}, title='{self.title}', completed={self.completed})"