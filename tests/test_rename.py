
from backend.filesystem import (
    root,
    create_folder,
    create_file,
    rename_item,
    get_path
)

print("\n========== RENAME TESTS ==========\n")

# Create two folders
create_folder(root, "Python")
python_folder = root.children[-1]

create_folder(root, "Java")
java_folder = root.children[-1]

# Create files with identical names in different folders
create_file(python_folder, "notes.txt", 100)
file1 = python_folder.children[-1]

create_file(java_folder, "notes.txt", 200)
file2 = java_folder.children[-1]

# TEST 1: Rename first file using ID
success, message = rename_item(file1.id, "python_notes.txt")

print("TEST 1 - Rename first file:", success)
print("Message:", message)

# TEST 2: Second file remains unchanged
print("TEST 2 - Second file unchanged:",
      file2.name == "notes.txt")

# TEST 3: Extension updated
print("TEST 3 - Extension updated:",
      file1.extension == "txt")

# TEST 4: Rename folder using ID
success, message = rename_item(
    python_folder.id, "Python_Projects"
)

print("TEST 4 - Rename folder:", success)
print("Message:", message)

# Create another notes.txt in the SAME parent
create_file(python_folder, "notes.txt", 50)

# TEST 5: Reject duplicate name in same folder
success, message = rename_item(file1.id, "notes.txt")

print("TEST 5 - Reject duplicate name:", not success)
print("Message:", message)

# TEST 6: Reject invalid ID
success, message = rename_item("invalid-id", "new.txt")

print("TEST 6 - Reject invalid ID:", not success)
print("Message:", message)

# TEST 7: Verify updated path
print("TEST 7 - Updated path:",
      get_path(file1) ==
      "/Root/Python_Projects/python_notes.txt")

print("\n========== TESTING COMPLETED ==========")
