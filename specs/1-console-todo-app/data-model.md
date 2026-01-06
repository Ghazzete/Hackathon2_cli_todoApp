# Data Model: In-Memory Python Console Todo App

## Entity: Todo

**Attributes**:
- `id` (integer): Unique identifier for the todo item
- `title` (string): The title/description of the todo item
- `completed` (boolean): Completion status of the todo item

**Validation Rules**:
- `id` must be a positive integer
- `title` must not be empty or contain only whitespace
- `completed` must be a boolean value (True/False)

**State Transitions**:
- `pending` → `completed`: When user marks todo as complete
- `completed` → `pending`: When user marks todo as pending

## Entity: TodoList

**Attributes**:
- `todos` (list): Collection of Todo objects
- `next_id` (integer): Counter for generating unique IDs

**Operations**:
- Add a Todo item to the list
- Remove a Todo item from the list by ID
- Update a Todo item by ID
- Retrieve all Todo items
- Find a Todo item by ID

**Validation Rules**:
- No duplicate IDs allowed
- IDs must be unique within the collection
- Must maintain sequential ID generation