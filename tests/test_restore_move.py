
from backend.filesystem import (
    root,
    recycle_bin,
    create_folder,
    create_file,
    delete_item,
    restore_single_item,
    move_item,
    find_folder_by_id,
    permanently_delete_item,
    is_in_tree
)

print("\n========== RESTORE AND MOVE TESTS ==========\n")

# TEST 1: Create folders
create_folder(root, "Python")
python_folder = root.children[-1]

create_folder(root, "Java")
java_folder = root.children[-1]

print("TEST 1 - Folder creation:",
      python_folder.name == "Python" and java_folder.name == "Java")


# TEST 2: Create and delete a file
create_file(python_folder, "notes.txt", 100)
notes = python_folder.children[-1]

delete_item(notes.id)

print("TEST 2 - File deleted:",
      notes in recycle_bin)


# TEST 3: Restore to original location
success, message = restore_single_item(notes)

print("TEST 3 - Restore to original location:",
      success and notes in python_folder.children)


# TEST 4: Move file to another folder
success, message = move_item(notes, java_folder)

print("TEST 4 - Move file:",
      success and notes in java_folder.children)


# TEST 5: Reject invalid destination
success, message = move_item(java_folder, notes)

print("TEST 5 - Reject file as destination:",
      not success)

print("Message:", message)


# TEST 6: Reject restoration of an active item
success, message = restore_single_item(notes)

print("TEST 6 - Reject active item restoration:",
      not success)

print("Message:", message)


# TEST 7: Restore to a specific folder using ID
create_folder(root, "Area1")
area1 = root.children[-1]

create_folder(root, "Area2")
area2 = root.children[-1]

create_folder(area1, "Backup")
backup1 = area1.children[-1]

create_folder(area2, "Backup")
backup2 = area2.children[-1]

create_file(backup1, "recover.txt", 50)
recover_file = backup1.children[-1]

delete_item(recover_file.id)

# Delete original parent folder
delete_item(backup1.id)

# Permanently delete original parent
permanently_delete_item(backup1)

# Restore into the second Backup folder using its ID
success, message = restore_single_item(
    recover_file, backup2.id
)

print("TEST 7 - Restore using unique folder ID:",
      success and recover_file in backup2.children)

print("Message:", message)

print("\n========== TESTING COMPLETED ==========")
