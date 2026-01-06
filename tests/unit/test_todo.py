"""
Unit tests for the Todo model in the In-Memory Console-Based Todo Application.
"""

import unittest
from src.models.todo import Todo


class TestTodo(unittest.TestCase):
    """
    Test cases for the Todo class.
    """

    def test_create_todo_valid(self):
        """Test creating a valid Todo instance."""
        todo = Todo(id=1, title="Test todo", completed=False)
        self.assertEqual(todo.id, 1)
        self.assertEqual(todo.title, "Test todo")
        self.assertFalse(todo.completed)

    def test_create_todo_with_completed_true(self):
        """Test creating a Todo with completed status as True."""
        todo = Todo(id=1, title="Test todo", completed=True)
        self.assertEqual(todo.id, 1)
        self.assertEqual(todo.title, "Test todo")
        self.assertTrue(todo.completed)

    def test_create_todo_empty_title_raises_value_error(self):
        """Test that creating a Todo with empty title raises ValueError."""
        with self.assertRaises(ValueError) as context:
            Todo(id=1, title="", completed=False)
        self.assertIn("cannot be empty", str(context.exception))

    def test_create_todo_whitespace_only_title_raises_value_error(self):
        """Test that creating a Todo with whitespace-only title raises ValueError."""
        with self.assertRaises(ValueError) as context:
            Todo(id=1, title="   ", completed=False)
        self.assertIn("cannot be empty", str(context.exception))

    def test_create_todo_trims_whitespace_from_title(self):
        """Test that creating a Todo trims leading/trailing whitespace from title."""
        todo = Todo(id=1, title="  Test todo  ", completed=False)
        self.assertEqual(todo.title, "Test todo")

    def test_mark_completed(self):
        """Test marking a todo as completed."""
        todo = Todo(id=1, title="Test todo", completed=False)
        todo.mark_completed()
        self.assertTrue(todo.completed)

    def test_mark_pending(self):
        """Test marking a todo as pending."""
        todo = Todo(id=1, title="Test todo", completed=True)
        todo.mark_pending()
        self.assertFalse(todo.completed)

    def test_str_representation(self):
        """Test the string representation of a Todo."""
        todo = Todo(id=1, title="Test todo", completed=False)
        expected = "[O] 1: Test todo"
        self.assertEqual(str(todo), expected)

        todo.completed = True
        expected = "[X] 1: Test todo"
        self.assertEqual(str(todo), expected)

    def test_repr_representation(self):
        """Test the detailed string representation of a Todo."""
        todo = Todo(id=1, title="Test todo", completed=True)
        expected = "Todo(id=1, title='Test todo', completed=True)"
        self.assertEqual(repr(todo), expected)


if __name__ == "__main__":
    unittest.main()