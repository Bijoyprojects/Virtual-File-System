
from backend.filesystem import (
    root,
    create_folder,
    create_file,
    delete_item,
    permanently_delete_item,
    Node
)

print("\n========== PARENT VALIDATION TESTS ==========\n")

# TEST 1: Create folder inside root
success, message = create_folder(root, "Python")
python_folder = root.children[-1]

print("TEST 1 - Valid folder parent:", success)

# TEST 2: Create file inside root
success, message = create_file(root, "notes.txt", 100)

print("TEST 2 - Valid file parent:", success)

# TEST 3: Reject file as parent
file_node = root.children[-1]

success, message = create_folder(file_node, "Invalid")

print("TEST 3 - Reject file as parent:", not success)
print("Message:", message)

# TEST 4: Reject detached folder
detached_folder = Node("Detached", True)

success, message = create_file(
    detached_folder, "test.txt", 50
)

print("TEST 4 - Reject detached folder:", not success)
print("Message:", message)

# TEST 5: Reject deleted folder as parent
delete_item(python_folder.id)
deleted_folder = next(
    item for item in __import__(
        "backend.filesystem", fromlist=["recycle_bin"]
    ).recycle_bin
    if item.name == "Python"
)

success, message = create_folder(deleted_folder, "Inside")

print("TEST 5 - Reject deleted folder:", not success)
print("Message:", message)

print("\n========== TESTING COMPLETED ==========")
