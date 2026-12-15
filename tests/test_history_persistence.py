
from backend import filesystem as fs

print("\n========== HISTORY PERSISTENCE TEST ==========\n")

# Create two folders
ok1, msg1 = fs.create_folder(fs.root, "History_A")
ok2, msg2 = fs.create_folder(fs.root, "History_B")

folder_a = next(
    (x for x in fs.root.children if x.name == "History_A"), None
)
folder_b = next(
    (x for x in fs.root.children if x.name == "History_B"), None
)

print("TEST 1 - Create folders:", ok1 and ok2)

if folder_a and folder_b:
    # Create file
    ok, msg = fs.create_file(folder_a, "history.txt", 100)
    print("TEST 2 - Create file:", ok, msg)

    if ok:
        item = next(
            (x for x in folder_a.children if x.name == "history.txt"),
            None
        )

        if item:
            # Move file
            ok, msg = fs.move_item(item, folder_b)
            print("TEST 3 - Move file:", ok, msg)

            # Delete file
            ok, msg = fs.delete_item(item.id)
            print("TEST 4 - Delete file:", ok, msg)

            # Restore file
            deleted = fs.find_recycle_bin_item_by_id(item.id)
            if deleted:
                ok, msg = fs.restore_single_item(deleted)
                print("TEST 5 - Restore file:", ok, msg)

# Save
ok, msg = fs.save_file_system()
print("TEST 6 - Save:", ok, msg)

print("Movement history entries:", len(fs.movement_history))
print("Recovery history entries:", len(fs.recovery_history))

print("\n========== TEST COMPLETED ==========")
