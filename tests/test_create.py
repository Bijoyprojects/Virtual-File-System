
from backend.filesystem import (
    root,
    Node,
    create_folder,
    create_file,
    delete_item
)

print("\n========== CREATE VALIDATION TESTS ==========\n")


# Create a valid parent folder
create_folder(root, "Python")
python_folder = root.children[-1]


# TEST 1: Create valid folder
success, message = create_folder(root, "Java")
print("TEST 1 - Valid folder creation:", success)


# TEST 2: Reject empty folder name
success, message = create_folder(root, "")
print("TEST 2 - Empty folder name rejected:", not success)
print("Message:", message)


# TEST 3: Reject duplicate folder name
success, message = create_folder(root, "Python")
print("TEST 3 - Duplicate folder rejected:", not success)
print("Message:", message)


# TEST 4: Reject invalid folder characters
success, message = create_folder(root, "My/Folder")
print("TEST 4 - Invalid folder name rejected:", not success)
print("Message:", message)


# TEST 5: Create valid file
success, message = create_file(
    python_folder, "notes.txt", 100
)
print("\nTEST 5 - Valid file creation:", success)


# TEST 6: Reject empty file name
success, message = create_file(
    python_folder, "", 100
)
print("TEST 6 - Empty file name rejected:", not success)
print("Message:", message)


# TEST 7: Reject duplicate file name
success, message = create_file(
    python_folder, "notes.txt", 100
)
print("TEST 7 - Duplicate file rejected:", not success)
print("Message:", message)


# TEST 8: Reject invalid file characters
success, message = create_file(
    python_folder, "my/file.txt", 100
)
print("TEST 8 - Invalid file name rejected:", not success)
print("Message:", message)


# TEST 9: Reject file without extension
success, message = create_file(
    python_folder, "notes", 100
)
print("TEST 9 - Missing extension rejected:", not success)
print("Message:", message)


# TEST 10: Reject invalid extension ending
success, message = create_file(
    python_folder, "notes.", 100
)
print("TEST 10 - Invalid extension rejected:", not success)
print("Message:", message)


# TEST 11: Reject zero file size
success, message = create_file(
    python_folder, "zero.txt", 0
)
print("TEST 11 - Zero size rejected:", not success)
print("Message:", message)


# TEST 12: Reject negative file size
success, message = create_file(
    python_folder, "negative.txt", -10
)
print("TEST 12 - Negative size rejected:", not success)
print("Message:", message)


# TEST 13: Reject non-numeric file size
success, message = create_file(
    python_folder, "invalid.txt", "hello"
)
print("TEST 13 - Non-numeric size rejected:", not success)
print("Message:", message)


# TEST 14: Reject infinite file size
success, message = create_file(
    python_folder, "infinite.txt", float("inf")
)
print("TEST 14 - Infinite size rejected:", not success)
print("Message:", message)


# TEST 15: Reject file as parent
file_node = python_folder.children[0]

success, message = create_folder(file_node, "Test")
print("\nTEST 15 - File rejected as parent:", not success)
print("Message:", message)


# TEST 16: Reject detached folder
detached_folder = Node("Detached", True)

success, message = create_folder(detached_folder, "Test")
print("TEST 16 - Detached folder rejected:", not success)
print("Message:", message)


# TEST 17: Reject deleted folder as parent
success, message = create_folder(root, "Temporary")
temporary_folder = root.children[-1]

delete_item(temporary_folder.id)

success, message = create_folder(temporary_folder, "Test")
print("TEST 17 - Deleted folder rejected:", not success)
print("Message:", message)


print("\n========== TESTING COMPLETED ==========")
