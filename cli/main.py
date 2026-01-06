#!/usr/bin/env python3
"""
Main CLI application for the In-Memory Console-Based Todo Application.

This module provides the main entry point for the application and implements
the menu-driven interface that allows users to interact with their todos.
"""

from src.services.todo_service import TodoService
from cli.helpers import (
    get_user_input,
    display_menu,
    display_todo,
    display_message,
    display_error,
    display_success
)


def main():
    """
    Main entry point for the Todo application.
    Initializes the service and starts the main menu loop.
    """
    # Initialize the TodoService
    todo_service = TodoService()

    print("Welcome to the Todo Application!")

    # Main application loop
    while True:
        display_menu()

        choice = get_user_input("Please select an option (1-6): ")

        if choice == "1":
            handle_add_todo(todo_service)
        elif choice == "2":
            handle_view_todos(todo_service)
        elif choice == "3":
            handle_update_todo(todo_service)
        elif choice == "4":
            handle_delete_todo(todo_service)
        elif choice == "5":
            handle_toggle_status(todo_service)
        elif choice == "6":
            handle_exit()
        else:
            display_error("Invalid option. Please select a number between 1 and 6.")


def handle_add_todo(service: TodoService):
    """
    Handle the 'Add Todo' menu option.

    Args:
        service (TodoService): The TodoService instance to use
    """
    print("\n--- Add New Todo ---")
    title = get_user_input("Enter todo title: ")

    if not title:
        display_error("Todo title cannot be empty.")
        return

    try:
        new_todo = service.add_todo(title)
        display_success(f"Todo '{new_todo.title}' added successfully with ID {new_todo.id}")
    except ValueError as e:
        display_error(str(e))


def handle_view_todos(service: TodoService):
    """
    Handle the 'View Todos' menu option.

    Args:
        service (TodoService): The TodoService instance to use
    """
    print("\n--- Your Todos ---")
    todos = service.get_all_todos()

    if not todos:
        display_message("No todos found.")
        return

    for todo in todos:
        display_todo(todo)


def handle_update_todo(service: TodoService):
    """
    Handle the 'Update Todo' menu option.

    Args:
        service (TodoService): The TodoService instance to use
    """
    print("\n--- Update Todo ---")

    # Get the ID of the todo to update
    id_input = get_user_input("Enter the ID of the todo to update: ")
    try:
        todo_id = int(id_input)
    except ValueError:
        display_error("Please enter a valid ID (number).")
        return

    # Check if the todo exists
    existing_todo = service.get_todo_by_id(todo_id)
    if existing_todo is None:
        display_error(f"Todo with ID {todo_id} not found.")
        return

    # Get the new title
    new_title = get_user_input(f"Enter new title for todo '{existing_todo.title}': ")

    if not new_title:
        display_error("Todo title cannot be empty.")
        return

    # Update the todo
    success = service.update_todo(todo_id, new_title)
    if success:
        display_success(f"Todo updated successfully.")
    else:
        display_error("Failed to update todo.")


def handle_delete_todo(service: TodoService):
    """
    Handle the 'Delete Todo' menu option.

    Args:
        service (TodoService): The TodoService instance to use
    """
    print("\n--- Delete Todo ---")

    # Get the ID of the todo to delete
    id_input = get_user_input("Enter the ID of the todo to delete: ")
    try:
        todo_id = int(id_input)
    except ValueError:
        display_error("Please enter a valid ID (number).")
        return

    # Check if the todo exists
    existing_todo = service.get_todo_by_id(todo_id)
    if existing_todo is None:
        display_error(f"Todo with ID {todo_id} not found.")
        return

    # Confirm deletion
    confirm = get_user_input(f"Are you sure you want to delete '{existing_todo.title}'? (y/N): ")
    if confirm.lower() not in ['y', 'yes']:
        display_message("Deletion cancelled.")
        return

    # Delete the todo
    success = service.delete_todo(todo_id)
    if success:
        display_success("Todo deleted successfully.")
    else:
        display_error("Failed to delete todo.")


def handle_toggle_status(service: TodoService):
    """
    Handle the 'Mark Complete/Pending' menu option.

    Args:
        service (TodoService): The TodoService instance to use
    """
    print("\n--- Mark Complete/Pending ---")

    # Get the ID of the todo to toggle
    id_input = get_user_input("Enter the ID of the todo to toggle: ")
    try:
        todo_id = int(id_input)
    except ValueError:
        display_error("Please enter a valid ID (number).")
        return

    # Check if the todo exists
    existing_todo = service.get_todo_by_id(todo_id)
    if existing_todo is None:
        display_error(f"Todo with ID {todo_id} not found.")
        return

    # Toggle the status
    success = service.toggle_todo_status(todo_id)
    if success:
        new_status = "completed" if existing_todo.completed else "pending"
        display_success(f"Todo marked as {new_status}.")
    else:
        display_error("Failed to update todo status.")


def handle_exit():
    """
    Handle the 'Exit' menu option.
    """
    print("\nThank you for using the Todo Application!")
    exit(0)


if __name__ == "__main__":
    main()