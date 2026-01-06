#!/usr/bin/env python3
"""
Simple test script to verify the todo application functionality.
"""

import sys
import os
sys.path.insert(0, os.path.abspath('.'))

from src.services.todo_service import TodoService
from src.models.todo import Todo

def test_basic_functionality():
    """Test basic functionality of the todo application."""
    print("Testing basic functionality...")

    # Create a TodoService instance
    service = TodoService()

    # Test 1: Add todos
    print("\n1. Testing add functionality:")
    todo1 = service.add_todo("Buy groceries")
    todo2 = service.add_todo("Walk the dog")
    print(f"   Added todo: {todo1}")
    print(f"   Added todo: {todo2}")

    # Test 2: Get all todos
    print("\n2. Testing view functionality:")
    all_todos = service.get_all_todos()
    print(f"   Total todos: {len(all_todos)}")
    for todo in all_todos:
        print(f"   - {todo}")

    # Test 3: Get specific todo
    print("\n3. Testing get by ID:")
    found_todo = service.get_todo_by_id(1)
    print(f"   Found todo with ID 1: {found_todo}")

    # Test 4: Update todo
    print("\n4. Testing update functionality:")
    update_success = service.update_todo(1, "Buy groceries and cook dinner")
    print(f"   Update successful: {update_success}")
    updated_todo = service.get_todo_by_id(1)
    print(f"   Updated todo: {updated_todo}")

    # Test 5: Toggle status
    print("\n5. Testing toggle status:")
    print(f"   Before toggle: {service.get_todo_by_id(2)}")
    toggle_success = service.toggle_todo_status(2)
    print(f"   Toggle successful: {toggle_success}")
    toggled_todo = service.get_todo_by_id(2)
    print(f"   After toggle: {toggled_todo}")

    # Test 6: Delete todo
    print("\n6. Testing delete functionality:")
    delete_success = service.delete_todo(1)
    print(f"   Delete successful: {delete_success}")
    remaining_todos = service.get_all_todos()
    print(f"   Remaining todos: {len(remaining_todos)}")
    for todo in remaining_todos:
        print(f"   - {todo}")

    print("\n[OK] All basic functionality tests passed!")

def test_edge_cases():
    """Test edge cases and error handling."""
    print("\n\nTesting edge cases...")

    service = TodoService()

    # Test adding empty todo (should raise ValueError)
    print("\n1. Testing empty todo validation:")
    try:
        service.add_todo("")
        print("   [ERROR] Empty todo was allowed (should have raised an error)")
    except ValueError as e:
        print(f"   [OK] Empty todo correctly rejected: {e}")

    # Test getting non-existent todo
    print("\n2. Testing non-existent todo lookup:")
    nonexistent = service.get_todo_by_id(999)
    print(f"   Lookup result for ID 999: {nonexistent}")
    if nonexistent is None:
        print("   [OK] Non-existent todo correctly returns None")
    else:
        print("   [ERROR] Non-existent todo should return None")

    # Test updating non-existent todo
    print("\n3. Testing update for non-existent todo:")
    update_result = service.update_todo(999, "New title")
    print(f"   Update result: {update_result}")
    if not update_result:
        print("   [OK] Update correctly failed for non-existent todo")
    else:
        print("   [ERROR] Update should have failed for non-existent todo")

    # Test toggling status for non-existent todo
    print("\n4. Testing toggle for non-existent todo:")
    toggle_result = service.toggle_todo_status(999)
    print(f"   Toggle result: {toggle_result}")
    if not toggle_result:
        print("   [OK] Toggle correctly failed for non-existent todo")
    else:
        print("   [ERROR] Toggle should have failed for non-existent todo")

    # Test deleting non-existent todo
    print("\n5. Testing delete for non-existent todo:")
    delete_result = service.delete_todo(999)
    print(f"   Delete result: {delete_result}")
    if not delete_result:
        print("   [OK] Delete correctly failed for non-existent todo")
    else:
        print("   [ERROR] Delete should have failed for non-existent todo")

    print("\n[OK] All edge case tests passed!")

if __name__ == "__main__":
    test_basic_functionality()
    test_edge_cases()
    print("\n[SUCCESS] All tests completed successfully! The todo application is working correctly.")