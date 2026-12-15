
from backend.filesystem import (
    root,
    create_folder,
    create_file,
    delete_item,
    get_storage_info
)

print("\n========== STORAGE TESTS ==========\n")

# TEST 1: Create folders
success, message = create_folder(root, "Documents")
documents = root.children[-1]

print("TEST 1 - Create Documents folder:", success)

success, message = create_folder(documents, "Projects")
projects = documents.children[-1]

print("TEST 2 - Create Projects folder:", success)

# TEST 3: Create files
success, message = create_file(
    documents, "notes.txt", 100
)
print("TEST 3 - Create first file:", success)

success, message = create_file(
    projects, "code.py", 250
)
print("TEST 4 - Create second file:", success)

# TEST 5: Check storage information
info = get_storage_info()

print("\nStorage Information:", info)

print(
    "TEST 5 - Total files:",
    info["total_files"] == 2
)

print(
    "TEST 6 - Total folders:",
    info["total_folders"] == 3
)

print(
    "TEST 7 - Total size:",
    info["total_size"] == 350
)

print(
    "TEST 8 - Recycle Bin initially empty:",
    info["recycle_bin_items"] == 0
)

# TEST 9: Delete one file
file_id = projects.children[0].id

success, message = delete_item(file_id)

print("\nTEST 9 - Delete file:", success)

# TEST 10: Check updated storage
info = get_storage_info()

print("Updated Storage Information:", info)

print(
    "TEST 10 - Active files after deletion:",
    info["total_files"] == 1
)

print(
    "TEST 11 - Recycle Bin count:",
    info["recycle_bin_items"] == 1
)

print(
    "TEST 12 - Active storage size:",
    info["total_size"] == 100
)

print("\n========== TESTING COMPLETED ==========")
