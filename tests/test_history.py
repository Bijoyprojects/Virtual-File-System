
from backend.filesystem import (
    root,
    recycle_bin,
    movement_history,
    recovery_history,
    create_folder,
    create_file,
    move_item,
    delete_item,
    restore_single_item,
    get_movement_history,
    get_recovery_history
)

print("\n========== HISTORY TESTS ==========\n")

# Create two folders
create_folder(root, "Source")
source = root.children[-1]

create_folder(root, "Destination")
destination = root.children[-1]

# TEST 1: Create a file
success, message = create_file(source, "notes.txt", 100)
file_node = source.children[-1]

print("TEST 1 - File creation:", success)

# TEST 2: Move the file
success, message = move_item(file_node, destination)

print("TEST 2 - Move file:", success)
print("Message:", message)

# TEST 3: Check movement history
history = get_movement_history()

print("\nMovement History:", history)

print(
    "TEST 3 - Movement recorded:",
    len(history) == 1
)

print(
    "TEST 4 - Movement history contains correct details:",
    len(history) > 0
    and "notes.txt" in history[0]
    and "/Root/Source/notes.txt" in history[0]
    and "/Root/Destination/notes.txt" in history[0]
)

# TEST 5: Delete the moved file
success, message = delete_item(file_node.id)

print("\nTEST 5 - Delete file:", success)

# TEST 6: Restore the file
deleted_item = recycle_bin[-1]

success, message = restore_single_item(deleted_item)

print("TEST 6 - Restore file:", success)
print("Message:", message)

# TEST 7: Check recovery history
history = get_recovery_history()

print("\nRecovery History:", history)

print(
    "TEST 7 - Recovery recorded:",
    len(history) == 1
)

print(
    "TEST 8 - Recovery history contains a record:",
    len(history) > 0 and isinstance(history[0], dict)
)

print("\n========== TESTING COMPLETED ==========")
