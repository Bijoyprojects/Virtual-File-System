# Virtual File System with Recycle Bin and Recovery

A Python-based Virtual File Management System that simulates a hierarchical file and folder structure using a General Tree Data Structure without creating actual files on the computer.

The project provides a web-based interface to manage files and folders, calculate storage utilization, track file movements, and recover deleted items.

## Features

- **File and Folder Management**
  - Create files and folders.
  - Rename files and folders.
  - Delete files and folders.
  - Move files and folders.

- **File System Management**
  - Hierarchical structure using a General Tree.
  - Unique ID-based identification.
  - Prevent duplicate names within the same folder.
  - Display complete file and folder paths.
  - Calculate total folder size, including subfolders.
  - Display storage utilization.

- **Recycle Bin and Recovery**
  - Move deleted items to the Recycle Bin.
  - Restore individual deleted items.
  - Restore all deleted items.
  - Recover items to alternative locations when the original parent folder is unavailable.
  - Permanently delete individual items.
  - Empty the Recycle Bin.

- **History Management**
  - Track file and folder movements.
  - Track recovery operations.
  - View movement and recovery history.
  - Clear history records.

- **Data Persistence**
  - Save the virtual file system data in JSON format.
  - Load previously saved data when the application starts.

## Technologies Used

- Python
- Flask
- HTML5
- CSS3
- JavaScript
- JSON

## Project Structure

```text
Virtual_File_System/
│
├── backend/
│   └── filesystem.py
│
├── data/
│   └── vfs.json
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── script.js
│
├── templates/
│   └── index.html
│
├── tests/
│   └── test_*.py
│
├── app.py
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Bijoyprojects/Virtual-File-System
```

### 2. Navigate to the Project Directory

```bash
cd Virtual_File_System
```

### 3. Create a Virtual Environment (Optional)

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
python app.py
```

### 6. Open in Browser

Visit:

```text
http://127.0.0.1:5000
```

## Testing

The project includes Python test files covering important operations such as:

- File and folder creation.
- Deletion and renaming.
- Nested folder operations.
- File movement.
- Recycle Bin functionality.
- Restore and recovery operations.
- Data persistence.
- Storage calculation.
- Search functionality.

Run individual tests from the project directory using:

```bash
python -m unittest discover -s tests
```

If your test files use standalone scripts rather than `unittest`, run them individually with Python.

## Learning Objectives

This project demonstrates practical implementation of:

- General Tree Data Structure.
- Tree traversal and searching.
- File and folder operations.
- Recursion.
- Data persistence using JSON.
- Flask web application development.
- Error handling and validation.
- Testing and debugging.

## Author

**Bijoy Krishna Banerjee**

B.Tech – Computer Science and Engineering

Dr. B. C. Roy Engineering College, Durgapur

---

*Developed as a college academic project.*