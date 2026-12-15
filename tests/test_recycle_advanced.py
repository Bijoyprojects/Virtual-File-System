
from backend.filesystem import (
    root,
    recycle_bin,
    create_folder,
    create_file,
    delete_item,
    find_recycle_bin_item_by_id,
    permanently_delete_item,
    empty_recycle_bin,
    restore_all_items,
    find_item_by_id
)

print("\n========== ADVANCED RECYCLE BIN TESTS ==========\n")

# ---------------------------------
# PART 1: PERMANENT DELETION
# ---------------------------------

create_folder(root, "PermanentTest")
folder = root.children[-1]

create_file(folder, "delete.txt", 100)
file_node = folder.children[-1]
file_id = file_node.id

success, message = delete_item(file_id)

print("TEST 1 - Delete file:", success)

deleted_item = find_recycle_bin_item_by_id(file_id)

print("TEST 2 - File found in Recycle Bin:", deleted_item is not None)

success, message = permanently_delete_item(deleted_item)

print("TEST 3 - Permanent deletion:", success)
print("Message:", message)

print(
    "TEST 4 - File removed from Recycle Bin:",
    find_recycle_bin_item_by_id(file_id) is None
)

# ---------------------------------
# PART 2: EMPTY RECYCLE BIN
# ---------------------------------

create_file(folder, "one.txt", 100)
file_one_id = folder.children[-1].id

create_file(folder, "two.txt", 200)
file_two_id = folder.children[-1].id

delete_item(file_one_id)
delete_item(file_two_id)

print("\nTEST 5 - Two files moved to Recycle Bin:", len(recycle_bin) == 2)

result = empty_recycle_bin()

print("Empty Recycle Bin result:", result)

print(
    "TEST 6 - Recycle Bin is empty:",
    len(recycle_bin) == 0
)

# ---------------------------------
# PART 3: RESTORE ALL ITEMS
# ---------------------------------

create_file(folder, "restore1.txt", 150)
restore_one_id = folder.children[-1].id

create_file(folder, "restore2.txt", 250)
restore_two_id = folder.children[-1].id

delete_item(restore_one_id)
delete_item(restore_two_id)

print("\nTEST 7 - Two files deleted:", len(recycle_bin) == 2)

success, result = restore_all_items()

print("Restore All result:", result)

restored_count = result["restored_count"]
remaining_items = result["remaining_items"]
failed_items = result["failed_items"]

print("Restored count:", restored_count)
print("Remaining items:", remaining_items)
print("Failed items:", failed_items)

print(
    "TEST 8 - Both files restored:",
    restored_count == 2
)

print(
    "TEST 9 - Recycle Bin empty after restoration:",
    len(recycle_bin) == 0
)

print(
    "TEST 10 - First file exists:",
    find_item_by_id(root, restore_one_id) is not None
)

print(
    "TEST 11 - Second file exists:",
    find_item_by_id(root, restore_two_id) is not None
)

print("\n========== TESTING COMPLETED ==========")
