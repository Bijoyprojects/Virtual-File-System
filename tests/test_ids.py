from backend.filesystem import (
    root,
    create_folder,
    create_file,
    find_item_by_id,
    delete_item,
    find_recycle_bin_item_by_id,
    find_folder_by_id
)

# Create two folders
create_folder(root, "Python")
create_folder(root, "Java")

python_folder = root.children[0]
java_folder = root.children[1]

# Create files with the same name
create_file(python_folder, "notes.txt", 100)
create_file(java_folder, "notes.txt", 200)

file1 = python_folder.children[0]
file2 = java_folder.children[0]

# Test ID lookup
result1 = find_item_by_id(root, file1.id)
result2 = find_item_by_id(root, file2.id)

print("File 1 found:", result1.name if result1 else "Not found")
print("File 2 found:", result2.name if result2 else "Not found")

print("Correct file 1:", result1 is file1)
print("Correct file 2:", result2 is file2)


# STEP: Test Recycle Bin ID lookup

# Delete the first file
delete_item(file1.id)

# Find deleted file using its ID
deleted_file = find_recycle_bin_item_by_id(file1.id)

print("Deleted file found:", deleted_file.name if deleted_file else "Not found")
print("Correct deleted file:", deleted_file is file1)



# TEST: Find folders with the same name using IDs


# TEST: Find folders with the same name using IDs

# Use the existing Python and Java folders
create_folder(python_folder, "Projects")
create_folder(java_folder, "Projects")

# Get the newly created Projects folders
folder1 = python_folder.children[-1]
folder2 = java_folder.children[-1]

# Search using unique IDs
result1 = find_folder_by_id(root, folder1.id)
result2 = find_folder_by_id(root, folder2.id)

print("Folder 1 found:", result1.name if result1 else "Not found")
print("Folder 2 found:", result2.name if result2 else "Not found")

print("Different IDs:", folder1.id != folder2.id)
print("Correct folder 1:", result1 is folder1)
print("Correct folder 2:", result2 is folder2)
