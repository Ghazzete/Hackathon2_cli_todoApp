# Todo Service Contract

## Purpose
This contract defines the interface and behavior of the Todo Service component for the In-Memory Python Console Todo App.

## Public Interface

### Todo Model
- `Todo(id: int, title: str, completed: bool)`: Data structure representing a todo item

### Todo Service
- `add_todo(title: str) -> Todo`: Creates a new todo with unique ID and pending status
- `get_all_todos() -> List[Todo]`: Returns all todos in the system
- `get_todo_by_id(id: int) -> Optional[Todo]`: Returns a specific todo or None if not found
- `update_todo(id: int, title: str) -> bool`: Updates a todo's title, returns success status
- `delete_todo(id: int) -> bool`: Removes a todo, returns success status
- `toggle_todo_status(id: int) -> bool`: Toggles completion status, returns success status

## Behavior Contracts

### Error Handling
- Invalid IDs return appropriate error indicators
- Empty titles are rejected with validation errors
- All operations handle edge cases gracefully

### Data Integrity
- IDs remain unique throughout the application lifecycle
- No duplicate todos are allowed
- Completion status is properly maintained

## Validation Rules
- Todo titles must not be empty or contain only whitespace
- IDs must be positive integers
- All operations maintain data consistency