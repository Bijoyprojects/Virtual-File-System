
from backend import filesystem as fs

print("\n========== NESTED LOAD AND RESTORE TEST ==========\n")

# TEST 1: Load saved data
success, message = fs.load_file_system()
print("TEST 1 - Load data:", success, message)

# TEST 2: Check Recycle Bin
print("TEST 2 - Recycle Bin items:", len(fs.recycle_bin))

# TEST 3: Check original parent references
for item in fs.recycle_bin:
    parent_name = (
        item.original_parent.name
        if item.original_parent else "Not found"
    )
    print(item.name, "-> Original parent:", parent_name)

# TEST 4: Restore all items
success, result = fs.restore_all_items()

print("TEST 4 - Restore all:", success, result)

# TEST 5: Check restored folder structure
print("\nTEST 5 - Restored structure:")

for item in fs.root.children:
    print(item.name)

    for child in item.children:
        print("  ", child.name)

        for file in child.children:
            print("      ", file.name)

print("\n========== TEST COMPLETED ==========")
