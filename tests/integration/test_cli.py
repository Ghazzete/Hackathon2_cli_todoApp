"""
Integration tests for the CLI interface of the In-Memory Console-Based Todo Application.
"""

import unittest
from io import StringIO
import sys
from unittest.mock import patch, MagicMock
from src.services.todo_service import TodoService
from cli.main import handle_add_todo, handle_view_todos, handle_update_todo, handle_delete_todo, handle_toggle_status


class TestCLIIntegration(unittest.TestCase):
    """
    Integration test cases for the CLI handlers.
    """

    def setUp(self):
        """Set up a fresh TodoService instance for each test."""
        self.service = TodoService()

    @patch('builtins.input', side_effect=['Test todo'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_add_todo_integration(self, mock_stdout, mock_input):
        """Test the add todo functionality end-to-end."""
        handle_add_todo(self.service)

        # Check that a todo was added
        todos = self.service.get_all_todos()
        self.assertEqual(len(todos), 1)
        self.assertEqual(todos[0].title, "Test todo")
        self.assertFalse(todos[0].completed)

    @patch('builtins.input', side_effect=['Test todo'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_add_and_view_todos_integration(self, mock_stdout, mock_input):
        """Test adding and viewing todos in sequence."""
        # Add a todo
        handle_add_todo(self.service)

        # Clear the output buffer
        mock_stdout.truncate(0)
        mock_stdout.seek(0)

        # View todos
        handle_view_todos(self.service)

        output = mock_stdout.getvalue()
        self.assertIn("Test todo", output)
        self.assertIn("[○]", output)  # Check for pending status indicator

    @patch('builtins.input', side_effect=['1', 'Updated todo'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_add_update_and_view_todos_integration(self, mock_stdout, mock_input):
        """Test adding, updating, and viewing todos in sequence."""
        # Add a todo
        handle_add_todo(self.service)

        # Clear the output buffer
        mock_stdout.truncate(0)
        mock_stdout.seek(0)

        # Update the todo
        handle_update_todo(self.service)

        # Clear the output buffer again
        mock_stdout.truncate(0)
        mock_stdout.seek(0)

        # View todos to confirm update
        handle_view_todos(self.service)

        output = mock_stdout.getvalue()
        self.assertIn("Updated todo", output)

    @patch('builtins.input', side_effect=['1', 'y'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_add_delete_and_verify_removal_integration(self, mock_stdout, mock_input):
        """Test adding, deleting, and verifying the todo is removed."""
        # Add a todo
        handle_add_todo(self.service)

        # Verify the todo exists
        todos_before = self.service.get_all_todos()
        self.assertEqual(len(todos_before), 1)

        # Clear the output buffer
        mock_stdout.truncate(0)
        mock_stdout.seek(0)

        # Delete the todo
        handle_delete_todo(self.service)

        # Verify the todo is gone
        todos_after = self.service.get_all_todos()
        self.assertEqual(len(todos_after), 0)

    @patch('builtins.input', side_effect=['1'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_add_toggle_and_verify_status_change_integration(self, mock_stdout, mock_input):
        """Test adding, toggling, and verifying status change."""
        # Add a todo
        handle_add_todo(self.service)

        # Get the todo to check initial status
        todos = self.service.get_all_todos()
        self.assertEqual(len(todos), 1)
        initial_status = todos[0].completed
        self.assertFalse(initial_status)  # Should start as pending

        # Clear the output buffer
        mock_stdout.truncate(0)
        mock_stdout.seek(0)

        # Toggle the status
        handle_toggle_status(self.service)

        # Check that status changed
        todos_after = self.service.get_all_todos()
        new_status = todos_after[0].completed
        self.assertNotEqual(initial_status, new_status)


class TestTodoServiceWithRealWorkflows(unittest.TestCase):
    """
    Test the TodoService with realistic user workflows.
    """

    def test_complete_workflow_crud_operations(self):
        """Test a complete workflow with Create, Read, Update, Delete operations."""
        service = TodoService()

        # 1. Create a todo
        todo1 = service.add_todo("Buy groceries")
        self.assertEqual(todo1.title, "Buy groceries")
        self.assertFalse(todo1.completed)

        # 2. Create another todo
        todo2 = service.add_todo("Walk the dog")
        self.assertEqual(todo2.title, "Walk the dog")
        self.assertFalse(todo2.completed)

        # 3. Read all todos
        all_todos = service.get_all_todos()
        self.assertEqual(len(all_todos), 2)

        # 4. Update a todo
        success = service.update_todo(todo1.id, "Buy groceries and cook dinner")
        self.assertTrue(success)

        # Verify update worked
        updated_todo = service.get_todo_by_id(todo1.id)
        self.assertEqual(updated_todo.title, "Buy groceries and cook dinner")

        # 5. Toggle status
        success = service.toggle_todo_status(todo2.id)
        self.assertTrue(success)

        # Verify status changed
        toggled_todo = service.get_todo_by_id(todo2.id)
        self.assertTrue(toggled_todo.completed)

        # 6. Delete a todo
        success = service.delete_todo(todo1.id)
        self.assertTrue(success)

        # Verify deletion
        all_todos_after_deletion = service.get_all_todos()
        self.assertEqual(len(all_todos_after_deletion), 1)
        self.assertEqual(all_todos_after_deletion[0].id, todo2.id)


if __name__ == "__main__":
    unittest.main()