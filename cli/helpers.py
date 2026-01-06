"""
Helper functions for the CLI interface of the In-Memory Console-Based Todo Application.
"""

def get_user_input(prompt: str) -> str:
    """
    Get input from the user with a given prompt.

    Args:
        prompt (str): The prompt to display to the user

    Returns:
        str: The user's input
    """
    return input(prompt).strip()


def display_menu():
    """
    Display the main menu options to the user.
    """
    print("\n" + "="*40)
    print("           TODO APPLICATION")
    print("="*40)
    print("1. Add Todo")
    print("2. View Todos")
    print("3. Update Todo")
    print("4. Delete Todo")
    print("5. Mark Complete/Pending")
    print("6. Exit")
    print("-"*40)


def display_todo(todo):
    """
    Display a single todo item in a formatted way.

    Args:
        todo: The todo object to display
    """
    status = "X" if todo.completed else "O"
    print(f"  [{status}] ID: {todo.id} | {todo.title}")


def display_message(message: str):
    """
    Display a message to the user.

    Args:
        message (str): The message to display
    """
    print(f"\n{message}")


def display_error(error: str):
    """
    Display an error message to the user.

    Args:
        error (str): The error message to display
    """
    print(f"\n❌ Error: {error}")


def display_success(message: str):
    """
    Display a success message to the user.

    Args:
        message (str): The success message to display
    """
    print(f"\n✅ {message}")