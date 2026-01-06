# In-Memory Console-Based Todo Application

A simple, menu-driven todo application built in Python that stores tasks in memory only. This application demonstrates clean, spec-driven development using the Agentic Dev Stack.

## Features

- Add, view, update, delete, and mark todos as complete/pending
- Menu-driven console interface
- In-memory data storage (no persistence)
- Input validation for all actions
- Continuous loop until user exits

## Requirements

- Python 3.13+
- No third-party libraries required (uses only standard library)

## Project Structure

```
src/
├── models/
│   └── todo.py          # Todo data model
├── services/
│   └── todo_service.py  # Business logic for todo operations
└── cli/
    ├── main.py          # Main CLI application entry point
    └── helpers.py       # CLI helper functions

tests/
├── unit/
│   ├── test_todo.py     # Todo model tests
│   └── test_todo_service.py  # Todo service tests
└── integration/
    └── test_cli.py      # CLI integration tests
```

## How to Run

1. Clone the repository
2. Navigate to the project directory
3. Run the application:
   ```bash
   python cli/main.py
   ```

## Usage

The application provides a menu-driven interface:

1. **Add Todo**: Create a new todo item with a title
2. **View Todos**: Display all existing todo items
3. **Update Todo**: Modify the title of an existing todo
4. **Delete Todo**: Remove a todo item
5. **Mark Complete/Pending**: Toggle the completion status of a todo
6. **Exit**: Quit the application

## Design Principles

- **Correctness**: All application behavior matches the defined requirements exactly
- **Simplicity**: Code is beginner-friendly and easy to reason about
- **Determinism**: No external dependencies, databases, or network calls
- **In-Memory Integrity**: All data is stored only in memory during runtime
- **Extensibility**: Clear separation of concerns for future API/database layers

## Testing

Run the unit tests:
```bash
python -m unittest tests.unit.test_todo tests.unit.test_todo_service -v
```

Run the functional test:
```bash
python test_application.py
```

## Architecture

The application follows a layered architecture:

- **Models**: Data structures (Todo class)
- **Services**: Business logic (TodoService class)
- **CLI**: User interface and interaction handling