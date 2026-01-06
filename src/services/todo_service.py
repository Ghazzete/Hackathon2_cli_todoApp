"""
TodoService for the In-Memory Console-Based Todo Application.

This module implements the business logic for managing todo items,
including adding, updating, deleting, and viewing todos.
"""

from typing import List, Optional
from src.models.todo import Todo


class TodoService:
    """
    Service class for managing todo items in memory.

    This service provides methods for all CRUD operations on todo items
    and maintains the in-memory storage of todos.
    """

    def __init__(self):
        """
        Initialize the TodoService with an empty list of todos
        and a counter for generating unique IDs.
        """
        self.todos: List[Todo] = []
        self._next_id = 1

    def _generate_id(self) -> int:
        """
        Generate a unique ID for a new todo.

        Returns:
            int: A unique ID for the new todo
        """
        new_id = self._next_id
        self._next_id += 1
        return new_id

    def add_todo(self, title: str) -> Todo:
        """
        Create a new todo with a unique ID and pending status.

        Args:
            title (str): The title of the new todo

        Returns:
            Todo: The newly created Todo object

        Raises:
            ValueError: If the title is invalid (empty or whitespace only)
        """
        new_id = self._generate_id()
        new_todo = Todo(id=new_id, title=title, completed=False)
        self.todos.append(new_todo)
        return new_todo

    def get_all_todos(self) -> List[Todo]:
        """
        Get all todos in the system.

        Returns:
            List[Todo]: A list of all Todo objects
        """
        return self.todos.copy()  # Return a copy to prevent external modification

    def get_todo_by_id(self, id: int) -> Optional[Todo]:
        """
        Get a specific todo by its ID.

        Args:
            id (int): The ID of the todo to retrieve

        Returns:
            Optional[Todo]: The Todo object if found, None otherwise
        """
        for todo in self.todos:
            if todo.id == id:
                return todo
        return None

    def update_todo(self, id: int, title: str) -> bool:
        """
        Update the title of an existing todo.

        Args:
            id (int): The ID of the todo to update
            title (str): The new title for the todo

        Returns:
            bool: True if the todo was updated, False if not found
        """
        todo = self.get_todo_by_id(id)
        if todo is None:
            return False

        # Validate the new title
        try:
            validated_title = todo._validate_title(title)
            todo.title = validated_title
            return True
        except ValueError:
            return False

    def delete_todo(self, id: int) -> bool:
        """
        Delete a todo by its ID.

        Args:
            id (int): The ID of the todo to delete

        Returns:
            bool: True if the todo was deleted, False if not found
        """
        todo = self.get_todo_by_id(id)
        if todo is None:
            return False

        self.todos.remove(todo)
        return True

    def toggle_todo_status(self, id: int) -> bool:
        """
        Toggle the completion status of a todo.

        Args:
            id (int): The ID of the todo to toggle

        Returns:
            bool: True if the status was toggled, False if not found
        """
        todo = self.get_todo_by_id(id)
        if todo is None:
            return False

        todo.completed = not todo.completed
        return True