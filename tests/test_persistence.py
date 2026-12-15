from backend import filesystem as fs

print("\n========== PERSISTENCE TEST ==========\n")

# TEST 1: Create a folder
success, message = fs.create_folder(fs.root, "Python")
print("TEST 1 - Create folder:", success, message)

# TEST 2: Find the folder
folder = fs.find_folder_by_id(
    fs.root,
    fs.root.children[0].id
)

# TEST 3: Create a file
success, message = fs.create_file(folder, "notes.txt", 100)
print("TEST 2 - Create file:", success, message)

# TEST 4: Delete the file
file_id = folder.children[0].id
success, message = fs.delete_item(file_id)
print("TEST 3 - Delete file:", success, message)

# TEST 5: Save file system
success, message = fs.save_file_system()
print("TEST 4 - Save data:", success, message)

print("\n========== TEST COMPLETED ==========")