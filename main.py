
import os
import math
from datetime import datetime


# STEP 1: Create Node class
class Node:
    def __init__(self, name, is_folder):
        self.name = name
        self.is_folder = is_folder
        self.size = 0
        self.extension = ""
        self.creation_date = datetime.now().strftime("%Y-%m-%d at %H:%M:%S")
        self.parent = None
        self.children = []


# STEP 2: Create Root folder
root = Node("Root", True)


# STEP 3: Create Recycle Bin
recycle_bin = []

movement_history = []

recovery_history = []

# STEP 3: Check duplicate names
def name_exists(parent, name):

    for child in parent.children:
        if child.name.lower() == name.lower():
            return True

    return False


# STEP 4: Create Folder
def create_folder(parent):

    folder_name = input("Enter folder name: ").strip()

    if not folder_name:
        print("Folder name cannot be empty!")
        return

    # Check invalid characters
    if "/" in folder_name or "\\" in folder_name:
        print("Invalid characters in folder name!")
        return

    if name_exists(parent, folder_name):
        print("A file or folder with this name already exists!")
        return

    new_folder = Node(folder_name, True)

    new_folder.parent = parent

    parent.children.append(new_folder)

    print("Folder created successfully!")



# STEP 5: Create File
def create_file(parent):

    file_name = input("Enter file name (example: Notes.txt): ").strip()

    if not file_name:
        print("File name cannot be empty!")
        return

    # Check invalid characters
    if "/" in file_name or "\\" in file_name:
        print("Invalid characters in file name!")
        return

    if name_exists(parent, file_name):
        print("A file or folder with this name already exists!")
        return

    if file_name.endswith(".") or "." not in file_name:
        print("Please enter a valid file extension!")
        return

    file_size = input("Enter file size in KB: ").strip()

    try:
        file_size = float(file_size)

        if not math.isfinite(file_size) or file_size <= 0:
            print("Please enter a valid positive file size!")
            return

    except ValueError:
        print("Please enter a valid number!")
        return

    new_file = Node(file_name, False)

    new_file.size = file_size

    new_file.extension = os.path.splitext(file_name)[1][1:]

    new_file.parent = parent

    parent.children.append(new_file)

    print("File created successfully!")




# STEP: Display tree with total folder size and creation date
def display_tree(node, level=0):

    indent = "    " * level

    if node.is_folder:

        total_size = calculate_size(node)

        print(indent + "[Folder] " + node.name)
        print(indent + "        Total Size:", total_size, "KB")
        print(indent + "        Created On:", node.creation_date)

    else:

        print(indent + "[File] " + node.name)
        print(indent + "        Size:", node.size, "KB")
        print(indent + "        Extension:", node.extension)
        print(indent + "        Created On:", node.creation_date)

    for child in node.children:
        display_tree(child, level + 1)


# STEP 7: Find folder by name
def find_folder(node, folder_name):

    if node.is_folder and node.name.lower() == folder_name.lower():
        return node

    for child in node.children:

        if child.is_folder:
            result = find_folder(child, folder_name)

            if result is not None:
                return result

    return None

def calculate_size(node):
    if not node.is_folder:
        return node.size
    total = 0
    for child in node.children:
        total += calculate_size(child)
    return total


# STEP: Calculate storage utilization
def storage_utilization(node):

    total_files = 0
    total_folders = 0

    if node.is_folder:
        total_folders += 1
    else:
        total_files += 1

    for child in node.children:
        files, folders = storage_utilization(child)

        total_files += files
        total_folders += folders

    return total_files, total_folders


def display_storage():

    files, folders = storage_utilization(root)

    total_size = calculate_size(root)

    print("\n========== STORAGE UTILIZATION ==========")
    print("Total Files:", files)
    print("Total Folders:", folders)
    print("Total Storage Used:", total_size, "KB")
    print("Recycle Bin Items:", len(recycle_bin))


# Check whether a folder still exists in the file system
def is_in_tree(node, target):

    if node is target:
        return True

    for child in node.children:

        if child.is_folder:
            if is_in_tree(child, target):
                return True

    return False


# STEP 8: Get full path of a file or folder
def get_path(node):

    path = []

    current = node

    while current is not None:
        path.append(current.name)
        current = current.parent

    path.reverse()

    return "/" + "/".join(path)



# Search file or folder

def search_item(node, search_name):

    if node.name.lower() == search_name.lower():

        print("\nItem Found!")
        print("Name:", node.name)
        print("Path:", get_path(node))

        if node.is_folder:
            print("Type: Folder")
        else:
            print("Type: File")
            print("Size:", node.size, "KB")
            print("Extension:", node.extension)

        print("Created On:", node.creation_date)

        return True

    for child in node.children:

        if search_item(child, search_name):
            return True

    return False


# STEP : Rename File or Folder

# STEP: Rename File or Folder
def rename_item(node):

    old_name = input("Enter current file/folder name: ").strip()

    item = None

    for child in node.children:
        if child.name.lower() == old_name.lower():
            item = child
            break

    if item is None:
        print("File or folder not found!")
        return

    new_name = input("Enter new name: ").strip()

    if not new_name:
        print("New name cannot be empty!")
        return

    # Check invalid characters
    if "/" in new_name or "\\" in new_name:
        print("Invalid characters in name!")
        return

    # Check file extension
    if not item.is_folder:
        if new_name.endswith(".") or "." not in new_name:
            print("Please enter a valid file extension!")
            return

    # Allow the same name
    if new_name.lower() == item.name.lower():
        print("The new name is the same as the old name!")
        return

    # Check duplicate names
    if name_exists(node, new_name):
        print("A file or folder with this name already exists!")
        return

    old_path = get_path(item)

    item.name = new_name

    # Update file extension
    if not item.is_folder:
        item.extension = os.path.splitext(new_name)[1][1:]

    print("Renamed successfully!")
    print("Old Path:", old_path)
    print("New Path:", get_path(item))


# STEP 6: Delete Item to Recycle Bin
def delete_item(node):

    name = input("Enter file/folder name to delete: ").strip()

    item = None

    for child in node.children:

        if child.name.lower() == name.lower():
            item = child
            break

    if item is None:
        print("File or folder not found!")
        return

    # Store original parent
    item.original_parent = node
    
    # Store original path before deletion
    item.original_path = get_path(item)

    # Store deleted item in Recycle Bin
    recycle_bin.append(item)

    # Remove item from original folder
    node.children.remove(item)

    print("Moved to Recycle Bin successfully!")
    print("Deleted Item:", item.name)
    
    

def permanently_delete_item():

    if not recycle_bin:
        print("\nRecycle Bin is empty!")
        return

    print("\n========== PERMANENT DELETE ==========")

    print("\nItems in Recycle Bin:")

    for index, item in enumerate(recycle_bin, start=1):

        print(f"\n{index}. Recycle Bin Item:")

        display_tree(item, 1)

        print("Original Path:", item.original_path)

    print("\n0. Cancel")

    choice = input("\nEnter item number to permanently delete: ")

    if not choice.isdigit():
        print("Invalid input!")
        return

    choice = int(choice)

    if choice == 0:
        print("Permanent deletion cancelled!")
        return

    if choice < 1 or choice > len(recycle_bin):
        print("Invalid item number!")
        return

    item = recycle_bin[choice - 1]

    confirm = input(
        f"Are you sure you want to permanently delete '{item.name}'? (yes/no): "
    ).lower()

    if confirm == "yes":

        recycle_bin.remove(item)

        print("\nItem permanently deleted!")
        print("Deleted Item:", item.name)

    else:
        print("\nPermanent deletion cancelled!")




# Restore items from Recycle Bin
def restore_item():

    if len(recycle_bin) == 0:
        print("Recycle Bin is empty!")
        return

    print("\n========== RESTORE OPTIONS ==========")
    print("1. Restore Single Item")
    print("2. Restore All Items")

    choice = input("Enter your choice: ").strip()

    if choice == "1":

        print("\n========== RECYCLE BIN ==========")

        for index, item in enumerate(recycle_bin, start=1):
            print(index, ".", item.name)

        try:
            item_choice = int(input("Enter item number to restore: "))

            if item_choice < 1 or item_choice > len(recycle_bin):
                print("Invalid item number!")
                return

        except ValueError:
            print("Please enter a valid number!")
            return

        item = recycle_bin[item_choice - 1]
        restore_single_item(item)

    elif choice == "2":

        print("\nRestoring all items...")

        restored_count = 0

        # Sort items by original path depth
        # Parent folders will come before their children

        sorted_items = sorted(
            recycle_bin[:],
            key=lambda item: len(item.original_path.split("/"))
        )

        for item in sorted_items:

            if item in recycle_bin:

                if restore_single_item(item):
                    restored_count += 1

        print("\n========== RESTORE SUMMARY ==========")
        print("Successfully Restored:", restored_count)
        print("Remaining in Recycle Bin:", len(recycle_bin))

    else:
        print("Invalid choice!")


# Restore one item
def restore_single_item(item):

    parent = item.original_parent
    original_path = item.original_path
    recovery_type = "Original Location"

    if parent is None or not is_in_tree(root, parent):

        print("\nOriginal parent folder does not exist for:", item.name)

        destination_name = input(
            "Enter alternative destination folder name (or 0 to skip): "
        ).strip()

        if destination_name == "0":
            print("Skipped:", item.name)
            return False

        parent = find_folder(root, destination_name)

        if parent is None:
            print("Destination folder not found! Skipped:", item.name)
            return False

        recovery_type = "Alternative Location"

    if name_exists(parent, item.name):
        print("Duplicate name! Skipped:", item.name)
        return False

    item.parent = parent
    parent.children.append(item)
    recycle_bin.remove(item)

    new_path = get_path(item)

    recovery_date = datetime.now().strftime("%Y-%m-%d at %H:%M:%S")

    recovery_history.append(
        f"{recovery_date} | {item.name} | "
        f"{original_path} -> {new_path} | {recovery_type}"
    )

    print("Restored successfully:", item.name)
    print("Restored Path:", new_path)

    return True


def is_descendant(node, target):
    # Returns True if target is inside node (or is node itself)
    if node is target:
        return True
    for child in node.children:
        if is_descendant(child, target):
            return True
    return False



def move_item(source, new_parent):

    # Prevent circular movement
    if new_parent is source or (source.is_folder and is_descendant(source, new_parent)):
        print("Cannot move a folder into itself or its subfolder!")
        return False

    # Check duplicate names
    if name_exists(new_parent, source.name):
        print("An item with this name already exists in the target folder!")
        return False

    # Store old path before moving
    old_path = get_path(source)

    # Move item
    source.parent.children.remove(source)
    source.parent = new_parent
    new_parent.children.append(source)

    # Store new path after moving
    new_path = get_path(source)

    # Record movement history
    movement_date = datetime.now().strftime("%Y-%m-%d at %H:%M:%S")

    movement_history.append(
        f"{movement_date} | {source.name} | {old_path} -> {new_path}"
    )

    print("File/Folder Moved successfully!")
    return True



# STEP 9: Main Menu
while True:

    print("\n========== VIRTUAL FILE SYSTEM ==========")
    print("1. Create Folder")
    print("2. Create File")
    print("3. Display File System")
    print("4. Search File/Folder")
    print("5. Display Full Paths")
    print("6. Rename File/Folder")
    print("7. Delete File/Folder")
    print("8. View Recycle Bin")
    print("9. Restore Item")
    print("10. Move File/Folder")
    print("11. Storage Utilization")
    print("12. Movement History")
    print("13. Recovery Status")
    print("14. Permanently Delete Item")
    print("15. Exit")
    
    
    choice = input("Enter your choice: ").strip()

    if choice == "1":

        parent_name = input("Enter parent folder name: ").strip()

        parent = find_folder(root, parent_name)

        if parent is None:
            print("Parent folder not found!")

        else:
            create_folder(parent)

    elif choice == "2":

        parent_name = input("Enter parent folder name: ").strip()

        parent = find_folder(root, parent_name)

        if parent is None:
            print("Parent folder not found!")

        else:
            create_file(parent)

    elif choice == "3":

        print("\n========== FILE SYSTEM ==========")
        display_tree(root)
    
    
    elif choice == "4":

        search_name = input("Enter file/folder name: ").strip()

        if not search_item(root, search_name):
            print("Item not found!")

    elif choice == "5":

        print("\n========== ALL FILE PATHS ==========")

        def show_paths(node):

            print(get_path(node))

            for child in node.children:
                show_paths(child)

        show_paths(root)
        
    
    elif choice == "6":

        parent_name = input("Enter parent folder name: ").strip()

        parent = find_folder(root, parent_name)

        if parent is None:
            print("Parent folder not found!")

        else:
            rename_item(parent)
            
    
    elif choice == "7":

        parent_name = input("Enter parent folder name: ").strip()

        parent = find_folder(root, parent_name)

        if parent is None:
            print("Parent folder not found!")

        else:
            delete_item(parent)
            
    
    elif choice == "8":

        print("\n========== RECYCLE BIN ==========")

        if len(recycle_bin) == 0:
            print("Recycle Bin is empty!")

        else:
            for index, item in enumerate(recycle_bin, start=1):

                print("\nItem Number:", index)
                print("Name:", item.name)

                if item.is_folder:
                    print("Type: Folder")
                else:
                    print("Type: File")
                    print("Size:", item.size, "KB")
                    print("Extension:", item.extension)

                print("Original Path:", item.original_path)
                print("Created On:", item.creation_date)

    elif choice == "9":
        restore_item()
        
    
    elif choice == "10":

        # Select the folder containing the item
        source_parent_name = input("Enter current parent folder name: ").strip()

        source_parent = find_folder(root, source_parent_name)

        if source_parent is None:
            print("Source parent folder not found!")

        else:
            item_name = input("Enter file/folder name to move: ").strip()

            source = None

            for child in source_parent.children:
                if child.name.lower() == item_name.lower():
                    source = child
                    break

            if source is None:
                print("File or folder not found!")

            else:
                # Select destination folder
                destination_name = input("Enter destination folder name: ").strip()

                destination = find_folder(root, destination_name)

                if destination is None:
                    print("Destination folder not found!")

                else:
                    move_item(source, destination)
                    
    elif choice == "11":
        display_storage()
        
    elif choice == "12":

        print("\n========== MOVEMENT HISTORY ==========")

        if len(movement_history) == 0:
            print("No movement history available!")

        else:
            for index, record in enumerate(movement_history, start=1):
                print(index, ".", record)
                
    elif choice == "13":

        print("\n========== RECOVERY STATUS ==========")

        if len(recovery_history) == 0:
            print("No recovery history available!")

        else:
            for index, record in enumerate(recovery_history, start=1):
                print(index, ".", record)
                
    elif choice == "14":
        permanently_delete_item()
        
    elif choice == "15":
    
        print("Exiting Virtual File System...")
        break
    
    else:
        print("Invalid choice! Please try again.")
