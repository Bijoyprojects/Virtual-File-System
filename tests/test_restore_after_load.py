
from backend import filesystem as fs

print("\n========== RESTORE AFTER LOAD TEST ==========\n")

# TEST 1: Load saved data
success, message = fs.load_file_system()
print("TEST 1 - Load:", success, message)

# TEST 2: Check Recycle Bin
print("TEST 2 - Recycle Bin items:", len(fs.recycle_bin))

# TEST 3: Find deleted file
if fs.recycle_bin:
    deleted_item = fs.recycle_bin[0]

    print("TEST 3 - Deleted item found:", True)

    # TEST 4: Check original parent
    print(
        "TEST 4 - Original parent:",
        deleted_item.original_parent.name
        if deleted_item.original_parent
        else "Not found"
    )

    # TEST 5: Restore file
    success, message = fs.restore_single_item(deleted_item)
    print("TEST 5 - Restore:", success, message)

    # TEST 6: Check restored file
    restored = fs.find_item_by_id(fs.root, deleted_item.id)
    print("TEST 6 - File restored:", restored is not None)

else:
    print("No deleted items found! Run test_persistence.py first.")

print("\n========== TEST COMPLETED ==========")
