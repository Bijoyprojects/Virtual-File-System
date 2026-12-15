# Virtual File System with Recycle Bin and Recovery

A Python-based Virtual File System that simulates a hierarchical file and folder structure using a **General Tree Data Structure** without creating actual files on the computer.

The project provides a web-based interface to manage files and folders, organize data, calculate storage utilization, search items, track file movements, and recover deleted items.

It uses **Flask** for the backend and **MongoDB Atlas** for persistent data storage.

## Features

### File and Folder Management
- Create files and folders.
- Rename files and folders.
- Delete files and folders.
- Move files and folders.
- Search for files and folders.
- Display complete file and folder paths.
- Unique ID-based identification.
- Prevent duplicate names within the same folder.

### File System Management
- Hierarchical structure using a General Tree.
- Calculate folder sizes, including nested contents.
- Display storage utilization.
- Navigate through folders and subfolders.

### Recycle Bin and Recovery
- Move deleted items to the Recycle Bin.
- Restore individual deleted items.
- Restore all deleted items.
- Recover items to alternative locations if the original parent folder is unavailable.
- Permanently delete individual items.
- Empty the Recycle Bin.

### History Management
- Track file and folder movements.
- Track recovery operations.
- View movement and recovery history.
- Clear history records.

### Data Persistence
- Store virtual file system data in MongoDB Atlas.
- Automatically load previously saved data when the application starts.
- Preserve files, folders, Recycle Bin contents, and history records.
- Support migration of existing JSON data to MongoDB.

## Technologies Used

- **Backend:** Python, Flask
- **Database:** MongoDB Atlas, PyMongo
- **Frontend:** HTML5, CSS3, JavaScript
- **Environment Variables:** python-dotenv
- **Data Structure:** General Tree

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
├── .env
├── .gitignore
├── vercel.json
└── README.md
```

*Note: The structure above describes the main project files. Some deployment or configuration files may vary.*

## Installation and Local Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Bijoyprojects/Virtual-File-System.git
```

### 2. Navigate to the Project Directory

```bash
cd Virtual-File-System
```

### 3. Create a Virtual Environment (Recommended)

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

### 5. Configure MongoDB Atlas

Create a MongoDB Atlas cluster and configure a database user.

Create a `.env` file in the project root directory:

```env
MONGODB_URI=your_mongodb_connection_string
```

Replace the placeholder with your MongoDB Atlas connection string.

The application uses the following database configuration:

- **Database:** `virtual_file_system`
- **Collection:** `filesystem_state`

**Important:** Never upload your `.env` file or expose your MongoDB credentials on GitHub.

### 6. Run the Application

```bash
python app.py
```

### 7. Open in Browser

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

Run the tests using:

```bash
python -m unittest discover -s tests
```

If your test files use standalone scripts rather than `unittest`, run them individually with Python.

## Deployment

The project is being prepared for deployment using **Vercel**.

For deployment:

1. Push the project to GitHub.
2. Import the GitHub repository into Vercel.
3. Configure the required deployment settings.
4. Add `MONGODB_URI` under Vercel Environment Variables.
5. Configure MongoDB Atlas network access to allow the deployed application to connect.
6. Deploy the project.

Keep database credentials private. Never commit `.env` to the repository.

## Learning Objectives

This project demonstrates practical implementation of:

- General Tree Data Structure.
- Tree traversal and searching.
- File and folder operations.
- Recursion.
- Database integration using MongoDB.
- Data persistence.
- Flask web application development.
- REST API development.
- Error handling and validation.
- Testing and debugging.

## Author

**Bijoy Krishna Banerjee**

B.Tech – Computer Science and Engineering

Dr. B. C. Roy Engineering College, Durgapur

---

*Developed as a college academic project.*