from backend import filesystem as fs

print("\n========== LOAD TEST ==========\n")

# TEST 1: Load saved data
success, message = fs.load_file_system()
print("TEST 1 - Load data:", success, message)

# TEST 2: Check root folder
print("TEST 2 - Root folder:", fs.root.name)

# TEST 3: Check active folders
print("TEST 3 - Active folders:")

for item in fs.root.children:
    print(" ", item.name)

# TEST 4: Check Recycle Bin
print("\nTEST 4 - Recycle Bin:")

for item in fs.get_recycle_bin_data():
    print(" ", item["name"], "|", item["original_path"])

# TEST 5: Check storage
print("\nTEST 5 - Storage:", fs.get_storage_info())

print("\n========== LOAD TEST COMPLETED ==========")