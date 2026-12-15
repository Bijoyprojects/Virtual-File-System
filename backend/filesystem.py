from pymongo.errors import PyMongoError
import os
import math
import uuid
import json
from datetime import datetime

from dotenv import load_dotenv
from pymongo import MongoClient

# LOAD ENVIRONMENT VARIABLES
load_dotenv()

# MONGODB CONNECTION
MONGODB_URI = os.getenv("MONGODB_URI")

client = MongoClient(
    MONGODB_URI,
    serverSelectionTimeoutMS=5000
) if MONGODB_URI else None

database = client["virtual_file_system"] if client is not None else None

collection = (
    database["filesystem_state"]
    if database is not None
    else None
)


# FILE SYSTEM DATA PATHS
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
DATA_FILE = os.path.join(DATA_DIR, "vfs.json")

# STEP 1: Node class
class Node:
    def __init__(self, name, is_folder):
        self.name = name
        self.is_folder = is_folder
        self.size = 0
        self.id = str(uuid.uuid4())
        self.extension = ""
        self.creation_date = datetime.now().strftime(
            "%Y-%m-%d at %H:%M:%S"
        )
        self.parent = None
        self.children = []


# STEP 2: Root folder
root = Node("Root", True)


# STEP 3: Recycle Bin and History
recycle_bin = []
movement_history = []
recovery_history = []


# STEP 4: Check duplicate names
def name_exists(parent, name):
    for child in parent.children:
        if child.name.lower() == name.lower():
            return True
    return False


# STEP 5: Calculate folder size
def calculate_size(node):
    if not node.is_folder:
        return node.size

    total = 0

    for child in node.children:
        total += calculate_size(child)

    return total


# STEP 6: Get full path
def get_path(node):
    path = []
    current = node

    while current is not None:
        path.append(current.name)
        current = current.parent

    path.reverse()

    return "/" + "/".join(path)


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


# STEP 8: Calculate storage utilization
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


# STEP 9: Check whether an item exists in the tree

# STEP 9: Check whether an item exists in the tree
def is_in_tree(node, target):

    if node is target:
        return True

    for child in node.children:

        # Check every direct child, including files
        if child is target:
            return True

        # Search inside folders
        if child.is_folder:
            if is_in_tree(child, target):
                return True

    return False


# STEP 10: Check descendant relationship
def is_descendant(node, target):

    if node is target:
        return True

    for child in node.children:

        if is_descendant(child, target):
            return True

    return False



# STEP 11: Create Folder
def create_folder(parent, folder_name):

    # Validate parent folder
    if not isinstance(parent, Node) or not parent.is_folder:
        return False, "Parent must be a valid folder!"

    if not is_in_tree(root, parent):
        return False, "Parent folder does not exist in the file system!"

    folder_name = folder_name.strip()

    if not folder_name:
        return False, "Folder name cannot be empty!"

    if "/" in folder_name or "\\" in folder_name:
        return False, "Invalid characters in folder name!"

    if name_exists(parent, folder_name):
        return False, "A file or folder with this name already exists!"

    new_folder = Node(folder_name, True)
    new_folder.parent = parent

    parent.children.append(new_folder)

    return True, "Folder created successfully!"




# STEP 12: Create File
def create_file(parent, file_name, file_size):

    # Validate parent folder
    if not isinstance(parent, Node) or not parent.is_folder:
        return False, "Parent must be a valid folder!"

    if not is_in_tree(root, parent):
        return False, "Parent folder does not exist in the file system!"

    file_name = file_name.strip()

    if not file_name:
        return False, "File name cannot be empty!"

    if "/" in file_name or "\\" in file_name:
        return False, "Invalid characters in file name!"

    if name_exists(parent, file_name):
        return False, "A file or folder with this name already exists!"

    if file_name.endswith(".") or "." not in file_name:
        return False, "Please enter a valid file extension!"

    try:
        file_size = float(file_size)

        if not math.isfinite(file_size) or file_size <= 0:
            return False, "Please enter a valid positive file size!"

    except (ValueError, TypeError):
        return False, "Please enter a valid number!"

    new_file = Node(file_name, False)

    new_file.size = file_size
    new_file.extension = os.path.splitext(file_name)[1][1:]
    new_file.parent = parent

    parent.children.append(new_file)

    return True, "File created successfully!"



# STEP 13: Convert file system tree into dictionary
def get_tree_data(node):

    data = {
        "name": node.name,
        "id": node.id,
        "is_folder": node.is_folder,
        "path": get_path(node),
        "creation_date": node.creation_date,
        "size": calculate_size(node) if node.is_folder else node.size,
        "extension": node.extension,
        "children": []
    }

    for child in node.children:
        data["children"].append(get_tree_data(child))

    return data



# STEP 14: Search All Matching Files and Folders
def search_item(node, search_name):

    results = []

    # Check current item
    if node.name.lower() == search_name.lower():
        results.append(node)

    # Search inside children
    for child in node.children:

        if child.is_folder:
            results.extend(search_item(child, search_name))

        elif child.name.lower() == search_name.lower():
            results.append(child)

    return results


# STEP 15: Find Item by Unique ID
def find_item_by_id(node, item_id):
    if node.id == item_id:
        return node

    for child in node.children:
        result = find_item_by_id(child, item_id)
        if result is not None:
            return result

    return None


# STEP 16: Find Folder by Unique ID
def find_folder_by_id(node, folder_id):
    if node.is_folder and node.id == folder_id:
        return node

    for child in node.children:
        result = find_folder_by_id(child, folder_id)
        if result is not None:
            return result

    return None



# STEP 15: Rename File or Folder Using Unique ID
def rename_item(item_id, new_name):

    new_name = new_name.strip()

    # Validate new name
    if not new_name:
        return False, "New name cannot be empty!"

    if "/" in new_name or "\\" in new_name:
        return False, "Invalid characters in name!"

    # Find item using unique ID
    item = find_item_by_id(root, item_id)

    if item is None:
        return False, "File or folder not found!"

    # Get parent folder
    parent = item.parent

    if parent is None:
        return False, "Root folder cannot be renamed!"

    # Validate parent
    if not is_in_tree(root, parent):
        return False, "Parent folder does not exist!"

    # Validate file extension
    if not item.is_folder:
        if new_name.endswith(".") or "." not in new_name:
            return False, "Please enter a valid file extension!"

    # Check whether name is unchanged
    if new_name.lower() == item.name.lower():
        return False, "The new name is the same as the old name!"

    # Prevent duplicate names
    if name_exists(parent, new_name):
        return False, "A file or folder with this name already exists!"

    # Save old path
    old_path = get_path(item)

    # Rename item
    item.name = new_name

    # Update file extension
    if not item.is_folder:
        item.extension = os.path.splitext(new_name)[1][1:]

    # Get new path
    new_path = get_path(item)

    return True, (
        f"Renamed successfully! "
        f"Old path: {old_path} | New path: {new_path}"
    )



# STEP 16: Delete File or Folder
def delete_item(item_id):

    # Find item using unique ID
    item = find_item_by_id(root, item_id)

    if item is None:
        return False, "File or folder not found!"

    # Get parent folder
    parent = item.parent

    # Prevent deleting Root
    if parent is None:
        return False, "Root folder cannot be deleted!"

    # Validate parent
    if not is_in_tree(root, parent):
        return False, "Invalid item location!"

    if item not in parent.children:
        return False, "Item does not exist in parent folder!"

    # Save original location
    item.original_parent = parent
    item.original_path = get_path(item)

    # Move item to Recycle Bin
    recycle_bin.append(item)

    # Remove item from active file system
    parent.children.remove(item)

    return True, f"{item.name} moved to Recycle Bin successfully!"


# STEP 17: Get Recycle Bin Data


def get_recycle_bin_data():

    items = []

    for item in recycle_bin:

        items.append({
            "id": item.id,
            "name": item.name,
            "type": "Folder" if item.is_folder else "File",
            "is_folder": item.is_folder,
            "original_path": item.original_path,
            "creation_date": item.creation_date,
            "size": calculate_size(item) if item.is_folder else item.size,
            "extension": item.extension
        })

    return items


# Find deleted item using unique ID
def find_recycle_bin_item_by_id(item_id):
    for item in recycle_bin:
        if item.id == item_id:
            return item

    return None






# STEP 18: Restore Deleted Item

# STEP 18: Restore Deleted Item
def restore_single_item(item, destination_id=None):

    # Check whether item is in Recycle Bin
    if item not in recycle_bin:
        return False, "Item not found in Recycle Bin!"

    parent = item.original_parent
    recovery_type = "Original Location"

    # Check whether original parent is still active
    if parent is None or not is_in_tree(root, parent):

        if destination_id is None:
            return False, "Original location not found. Select another folder!"

        parent = find_folder_by_id(root, destination_id)

        if parent is None:
            return False, "Destination folder not found!"

        recovery_type = "Alternative Location"

    # Check destination
    if not parent.is_folder or not is_in_tree(root, parent):
        return False, "Invalid destination folder!"

    # Prevent duplicate names
    if name_exists(parent, item.name):
        return False, "An item with this name already exists!"

    # Restore item
    parent.children.append(item)
    item.parent = parent
    recycle_bin.remove(item)

    recovery_history.append({
        "name": item.name,
        "recovery_type": recovery_type,
        "restored_to": get_path(parent),
        "date": datetime.now().strftime("%Y-%m-%d at %H:%M:%S")
    })

    return True, "Item restored successfully!"


# STEP 19: Get Recovery History
def get_recovery_history():

    return recovery_history.copy()


# STEP 20: Move File or Folder

# STEP 20: Move File or Folder
def move_item(source, new_parent):

    # Check whether source exists in active file system
    if not is_in_tree(root, source):
        return False, "Source item does not exist in the file system!"

    # Check whether destination exists in active file system
    if not is_in_tree(root, new_parent):
        return False, "Destination folder does not exist!"

    # Check whether destination is a folder
    if not new_parent.is_folder:
        return False, "Destination must be a folder!"

    # Prevent moving root
    if source is root or source.parent is None:
        return False, "Root folder cannot be moved!"

    # Verify source-parent relationship
    if source not in source.parent.children:
        return False, "Invalid source location!"

    # Prevent moving into itself or its descendants
    if source is new_parent or (
        source.is_folder and is_descendant(source, new_parent)
    ):
        return False, "Cannot move a folder into itself or its subfolder!"

    # Check whether it is already in the destination
    if source.parent is new_parent:
        return False, "Item is already in this folder!"

    # Check duplicate names
    if name_exists(new_parent, source.name):
        return False, "An item with this name already exists in the destination!"

    # Save old path
    old_path = get_path(source)

    # Move item
    source.parent.children.remove(source)
    source.parent = new_parent
    new_parent.children.append(source)

    # Get new path
    new_path = get_path(source)

    # Record movement history
    movement_date = datetime.now().strftime("%Y-%m-%d at %H:%M:%S")

    movement_history.append(
        f"{movement_date} | {source.name} | {old_path} -> {new_path}"
    )

    return True, f"Item moved successfully! New path: {new_path}"


# STEP 21: Get Movement History
def get_movement_history():

    return movement_history.copy()



# STEP 22: Permanently Delete Item
def permanently_delete_item(item):

    if item not in recycle_bin:
        return False, "Item not found in Recycle Bin!"

    # Remove item permanently from Recycle Bin
    recycle_bin.remove(item)

    return True, f"'{item.name}' permanently deleted!"



# STEP 23: Get Storage Information
def get_storage_info():

    files, folders = storage_utilization(root)

    total_size = calculate_size(root)

    return {
        "total_files": files,
        "total_folders": folders,
        "total_size": total_size,
        "recycle_bin_items": len(recycle_bin)
    }



# STEP 24: Get All File Paths
def get_all_paths(node=None):

    if node is None:
        node = root

    paths = [get_path(node)]

    for child in node.children:
        paths.extend(get_all_paths(child))

    return paths



# STEP 25: Restore All Items
def restore_all_items(destination_id=None):

    if not recycle_bin:
        return False, "Recycle Bin is empty!"

    restored_count = 0
    failed_items = []

    # Restore parent folders before their children
    sorted_items = sorted(
        recycle_bin[:],
        key=lambda item: len(item.original_path.split("/"))
    )

    for item in sorted_items:

        if item in recycle_bin:

            success, message = restore_single_item(
                item, destination_id
            )

            if success:
                restored_count += 1

            else:
                failed_items.append({
                    "name": item.name,
                    "reason": message
                })

    return True, {
        "restored_count": restored_count,
        "remaining_items": len(recycle_bin),
        "failed_items": failed_items
    }



# STEP 26: Empty Recycle Bin
def empty_recycle_bin():

    if not recycle_bin:
        return False, "Recycle Bin is already empty!"

    deleted_count = len(recycle_bin)

    # Permanently remove all items
    recycle_bin.clear()

    return True, f"{deleted_count} item(s) permanently deleted!"

# STEP - JSON PERSISTENCE

def node_to_dict(node):
    return {
        "name": node.name,
        "is_folder": node.is_folder,
        "size": node.size,
        "id": node.id,
        "extension": node.extension,
        "creation_date": node.creation_date,
        "children": [
            node_to_dict(child)
            for child in node.children
        ]
    }
    
    
def dict_to_node(data, parent=None):
    node = Node(
        data["name"],
        data["is_folder"]
    )

    node.id = data["id"]
    node.size = data["size"]
    node.extension = data["extension"]
    node.creation_date = data["creation_date"]
    node.parent = parent

    node.children = []

    for child_data in data.get("children", []):
        child = dict_to_node(child_data, node)
        node.children.append(child)

    return node


def save_file_system():
    try:
        if collection is None:
            return False, "MongoDB connection is not configured!"

        data = {
            "_id": "main",
            "version": 1,

            "root": node_to_dict(root),

            "recycle_bin": [
                {
                    "node": node_to_dict(item),
                    "original_path": item.original_path,
                    "original_parent_id": (
                        item.original_parent.id
                        if getattr(item, "original_parent", None)
                        else None
                    )
                }
                for item in recycle_bin
            ],

            "movement_history": movement_history,
            "recovery_history": recovery_history
        }

        collection.replace_one(
            {"_id": "main"},
            data,
            upsert=True
        )

        return True, "File system saved to MongoDB successfully!"

    except Exception as error:
        return False, f"Saving failed: {error}"




def load_file_system():
    global root

    try:
        if collection is None:
            return False, "MongoDB connection is not configured!"

        # STEP 1: Try loading data from MongoDB
        data = collection.find_one({"_id": "main"})

        migrated_from_json = False

        # STEP 2: If MongoDB is empty, check local JSON file
        if data is None:

            if not os.path.exists(DATA_FILE):
                return False, "No saved data found!"

            with open(DATA_FILE, "r", encoding="utf-8") as file:
                data = json.load(file)

            migrated_from_json = True

        # STEP 3: Validate data
        if not isinstance(data, dict) or "root" not in data:
            return False, "Invalid file system data!"

        # STEP 4: Rebuild active tree
        loaded_root = dict_to_node(data["root"])

        if not loaded_root.is_folder:
            return False, "Invalid root folder!"

        # STEP 5: Rebuild Recycle Bin
        loaded_recycle_bin = []

        for item_data in data.get("recycle_bin", []):

            item = dict_to_node(item_data["node"])

            item.original_path = item_data["original_path"]

            item.original_parent_id = item_data.get(
                "original_parent_id"
            )

            loaded_recycle_bin.append(item)

        # STEP 6: Create ID lookup for all nodes
        id_map = {}

        def register_nodes(node):
            id_map[node.id] = node

            for child in node.children:
                register_nodes(child)

        register_nodes(loaded_root)

        for item in loaded_recycle_bin:
            register_nodes(item)

        # STEP 7: Restore original parent references
        for item in loaded_recycle_bin:

            parent_id = item.original_parent_id

            item.original_parent = id_map.get(parent_id)

        # STEP 8: Preserve the existing root object
        root.name = loaded_root.name
        root.is_folder = loaded_root.is_folder
        root.size = loaded_root.size
        root.id = loaded_root.id
        root.extension = loaded_root.extension
        root.creation_date = loaded_root.creation_date
        root.parent = None
        root.children = loaded_root.children

        for child in root.children:
            child.parent = root

        # Correct references to the actual Root object
        for item in loaded_recycle_bin:

            if item.original_parent_id == root.id:
                item.original_parent = root

        # STEP 9: Restore global lists
        recycle_bin.clear()
        recycle_bin.extend(loaded_recycle_bin)

        movement_history.clear()
        movement_history.extend(data.get("movement_history", []))

        recovery_history.clear()
        recovery_history.extend(data.get("recovery_history", []))

        # STEP 10: Migrate JSON data to MongoDB if necessary
        if migrated_from_json:

            success, message = save_file_system()

            if not success:
                return False, (
                    "Data loaded from JSON, but MongoDB migration failed: "
                    + message
                )

            return True, "File system loaded from JSON and migrated to MongoDB successfully!"

        return True, "File system loaded from MongoDB successfully!"

    except Exception as error:
        return False, f"Loading failed: {error}"

# Clear movement history
def clear_movement_history():
    movement_history.clear()
    return True, "Movement history cleared successfully!"


# Clear recovery history
def clear_recovery_history():
    recovery_history.clear()
    return True, "Recovery history cleared successfully!"
