"""
Unit tests for the TodoService in the In-Memory Console-Based Todo Application.
"""

import unittest
from src.services.todo_service import TodoService
from src.models.todo import Todo


class TestTodoService(unittest.TestCase):
    """
    Test cases for the TodoService class.
    """

    def setUp(self):
        """Set up a fresh TodoService instance for each test."""
        self.service = TodoService()

    def test_add_todo_creates_new_todo(self):
        """Test that adding a todo creates a new Todo instance."""
        result = self.service.add_todo("Test todo")

        self.assertIsInstance(result, Todo)
        self.assertEqual(result.title, "Test todo")
        self.assertFalse(result.completed)
        self.assertEqual(len(self.service.todos), 1)

    def test_add_todo_assigns_unique_ids(self):
        """Test that adding multiple todos assigns unique IDs."""
        todo1 = self.service.add_todo("First todo")
        todo2 = self.service.add_todo("Second todo")

        self.assertEqual(todo1.id, 1)
        self.assertEqual(todo2.id, 2)
        self.assertNotEqual(todo1.id, todo2.id)

    def test_get_all_todos_returns_all_todos(self):
        """Test that get_all_todos returns all todos."""
        self.service.add_todo("First todo")
        self.service.add_todo("Second todo")

        todos = self.service.get_all_todos()

        self.assertEqual(len(todos), 2)
        self.assertEqual(todos[0].title, "First todo")
        self.assertEqual(todos[1].title, "Second todo")

    def test_get_all_todos_returns_copy_of_list(self):
        """Test that get_all_todos returns a copy of the internal list."""
        self.service.add_todo("Test todo")
        original_list = self.service.todos
        returned_list = self.service.get_all_todos()

        self.assertIsNot(returned_list, original_list)
        self.assertEqual(len(returned_list), len(original_list))

    def test_get_todo_by_id_finds_existing_todo(self):
        """Test that get_todo_by_id finds an existing todo."""
        added_todo = self.service.add_todo("Test todo")
        found_todo = self.service.get_todo_by_id(added_todo.id)

        self.assertEqual(found_todo.id, added_todo.id)
        self.assertEqual(found_todo.title, added_todo.title)

    def test_get_todo_by_id_returns_none_for_nonexistent_todo(self):
        """Test that get_todo_by_id returns None for a non-existent todo."""
        result = self.service.get_todo_by_id(999)

        self.assertIsNone(result)

    def test_update_todo_updates_title_successfully(self):
        """Test that update_todo updates the title successfully."""
        todo = self.service.add_todo("Original title")
        success = self.service.update_todo(todo.id, "Updated title")

        self.assertTrue(success)
        self.assertEqual(todo.title, "Updated title")

    def test_update_todo_returns_false_for_nonexistent_todo(self):
        """Test that update_todo returns False for a non-existent todo."""
        success = self.service.update_todo(999, "Updated title")

        self.assertFalse(success)

    def test_update_todo_with_empty_title_returns_false(self):
        """Test that update_todo returns False when updating with empty title."""
        todo = self.service.add_todo("Original title")
        success = self.service.update_todo(todo.id, "")

        self.assertFalse(success)
        self.assertEqual(todo.title, "Original title")

    def test_delete_todo_removes_todo_successfully(self):
        """Test that delete_todo removes the todo successfully."""
        todo = self.service.add_todo("Test todo")
        initial_count = len(self.service.todos)

        success = self.service.delete_todo(todo.id)

        self.assertTrue(success)
        self.assertEqual(len(self.service.todos), initial_count - 1)
        self.assertIsNone(self.service.get_todo_by_id(todo.id))

    def test_delete_todo_returns_false_for_nonexistent_todo(self):
        """Test that delete_todo returns False for a non-existent todo."""
        success = self.service.delete_todo(999)

        self.assertFalse(success)

    def test_toggle_todo_status_changes_status(self):
        """Test that toggle_todo_status changes the completion status."""
        todo = self.service.add_todo("Test todo")
        original_status = todo.completed

        success = self.service.toggle_todo_status(todo.id)

        self.assertTrue(success)
        self.assertNotEqual(todo.completed, original_status)

    def test_toggle_todo_status_returns_false_for_nonexistent_todo(self):
        """Test that toggle_todo_status returns False for a non-existent todo."""
        success = self.service.toggle_todo_status(999)

        self.assertFalse(success)

    def test_add_todo_with_empty_title_raises_value_error(self):
        """Test that adding a todo with empty title raises ValueError."""
        with self.assertRaises(ValueError):
            self.service.add_todo("")


if __name__ == "__main__":
    unittest.main()