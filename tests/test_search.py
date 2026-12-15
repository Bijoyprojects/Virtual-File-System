
from backend.filesystem import (
    root,
    create_folder,
    create_file,
    search_item,
    get_path
)

print("\n========== SEARCH TESTS ==========\n")

# Create two folders
create_folder(root, "Python")
python_folder = root.children[-1]

create_folder(root, "Java")
java_folder = root.children[-1]

# Create same filename in both folders
create_file(python_folder, "notes.txt", 100)
create_file(java_folder, "notes.txt", 200)

# Search for notes.txt
results = search_item(root, "notes.txt")

print("TEST 1 - Find duplicate filenames:",
      len(results) == 2)

# Display results
for item in results:
    print("Name:", item.name)
    print("ID:", item.id)
    print("Path:", get_path(item))
    print("--------------------")

# Check unique IDs
print("TEST 2 - Unique IDs:",
      results[0].id != results[1].id)

# Search for a folder
folder_results = search_item(root, "Python")

print("TEST 3 - Find folder:",
      len(folder_results) == 1 and
      folder_results[0] is python_folder)

# Search for missing item
missing_results = search_item(root, "missing.txt")

print("TEST 4 - Missing item:",
      len(missing_results) == 0)

print("\n========== TESTING COMPLETED ==========")
