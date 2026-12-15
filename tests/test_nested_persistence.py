
from backend import filesystem as fs

print("\n========== NESTED PERSISTENCE TEST ==========\n")

# TEST 1: Create Projects folder
success, message = fs.create_folder(fs.root, "Projects")
print("TEST 1 - Create Projects:", success, message)

projects = fs.root.children[0]

# TEST 2: Create Python folder
success, message = fs.create_folder(projects, "Python")
print("TEST 2 - Create Python:", success, message)

python_folder = projects.children[0]

# TEST 3: Create notes.txt
success, message = fs.create_file(python_folder, "notes.txt", 150)
print("TEST 3 - Create notes.txt:", success, message)

# TEST 4: Delete Python folder
python_id = python_folder.id
success, message = fs.delete_item(python_id)
print("TEST 4 - Delete Python:", success, message)

# TEST 5: Delete Projects folder
projects_id = projects.id
success, message = fs.delete_item(projects_id)
print("TEST 5 - Delete Projects:", success, message)

# TEST 6: Save everything
success, message = fs.save_file_system()
print("TEST 6 - Save data:", success, message)

print("\n========== RECYCLE BIN ==========")

for item in fs.recycle_bin:
    print(
        item.name,
        "| Original path:",
        item.original_path,
        "| Original parent:",
        item.original_parent.name
    )

print("\n========== TEST COMPLETED ==========")
