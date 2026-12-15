
from backend.filesystem import (
    root,
    create_folder,
    create_file,
    delete_item,
    find_item_by_id,
    find_recycle_bin_item_by_id,
    get_path,
    recycle_bin
)

print("\n========== DELETE TESTS ==========\n")


# Create two folders
create_folder(root, "Python")
python_folder = root.children[-1]

create_folder(root, "Java")
java_folder = root.children[-1]


# Create files with identical names
create_file(python_folder, "notes.txt", 100)
file1 = python_folder.children[-1]

create_file(java_folder, "notes.txt", 200)
file2 = java_folder.children[-1]


# TEST 1: Delete first file using its unique ID
success, message = delete_item(file1.id)

print("TEST 1 - Delete first file:", success)
print("Message:", message)


# TEST 2: First file should not exist in active tree
print(
    "TEST 2 - File removed from active tree:",
    find_item_by_id(root, file1.id) is None
)


# TEST 3: Second file should remain unchanged
print(
    "TEST 3 - Second file unchanged:",
    find_item_by_id(root, file2.id) is file2
)


# TEST 4: Deleted file should exist in Recycle Bin
print(
    "TEST 4 - File found in Recycle Bin:",
    find_recycle_bin_item_by_id(file1.id) is file1
)


# TEST 5: Original path should be saved
print(
    "TEST 5 - Original path saved:",
    file1.original_path == "/Root/Python/notes.txt"
)


# TEST 6: Delete a folder using its unique ID
success, message = delete_item(python_folder.id)

print("\nTEST 6 - Delete folder:", success)
print("Message:", message)


# TEST 7: Folder removed from active tree
print(
    "TEST 7 - Folder removed from active tree:",
    find_item_by_id(root, python_folder.id) is None
)


# TEST 8: Folder found in Recycle Bin
print(
    "TEST 8 - Folder found in Recycle Bin:",
    find_recycle_bin_item_by_id(python_folder.id)
    is python_folder
)


# TEST 9: Reject invalid ID
success, message = delete_item("invalid-id")

print(
    "TEST 9 - Reject invalid ID:",
    not success
)
print("Message:", message)


# TEST 10: Reject Root deletion
success, message = delete_item(root.id)

print(
    "TEST 10 - Reject Root deletion:",
    not success
)
print("Message:", message)


# TEST 11: Root should still exist
print(
    "TEST 11 - Root still exists:",
    find_item_by_id(root, root.id) is root
)


print("\n========== TESTING COMPLETED ==========")
