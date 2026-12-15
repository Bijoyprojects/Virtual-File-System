
from flask import Flask, render_template, request, jsonify
from backend import filesystem as fs

app = Flask(__name__)

# Load previously saved data when Flask starts.
fs.load_file_system()


def save_and_respond(result):
    """Save data after a successful operation and return its result."""
    if isinstance(result, tuple):
        success, message = result

        if success:
            saved, save_message = fs.save_file_system()

            if not saved:
                return jsonify({
                    "success": False,
                    "message": f"{message} However, {save_message}"
                }), 500

        return jsonify({
            "success": success,
            "message": message
        })

    return jsonify({
        "success": True,
        "result": result
    })


@app.route("/")
def home():
    return render_template("index.html")


# 1. Display file and folder structure
@app.route("/api/tree", methods=["GET"])
def get_tree():
    return jsonify(fs.get_tree_data(fs.root))


# 2. Create folder
@app.route("/api/create-folder", methods=["POST"])
def create_folder():
    data = request.get_json() or {}

    parent = fs.find_folder_by_id(
        fs.root,
        data.get("parent_id")
    )
    if parent is None:
        return jsonify({"success": False, "message": "Parent folder not found!"}), 404

    result = fs.create_folder(parent, data.get("name", ""))
    return save_and_respond(result)


# 3. Create file
@app.route("/api/create-file", methods=["POST"])
def create_file():
    data = request.get_json() or {}

    parent = fs.find_folder_by_id(
        fs.root,
        data.get("parent_id")
    )
    if parent is None:
        return jsonify({"success": False, "message": "Parent folder not found!"}), 404

    result = fs.create_file(
        parent,
        data.get("name", ""),
        data.get("size", 0)
    )
    return save_and_respond(result)


# 4. Rename file or folder
@app.route("/api/rename", methods=["POST"])
def rename_item():
    data = request.get_json() or {}

    result = fs.rename_item(
        data.get("id"),
        data.get("name", "")
    )
    return save_and_respond(result)


# 5. Delete file or folder
@app.route("/api/delete", methods=["POST"])
def delete_item():
    data = request.get_json() or {}

    result = fs.delete_item(data.get("id"))
    return save_and_respond(result)


# 6. Display Recycle Bin
@app.route("/api/recycle-bin", methods=["GET"])
def get_recycle_bin():
    return jsonify(fs.get_recycle_bin_data())


# 7. Restore deleted item
@app.route("/api/restore", methods=["POST"])
def restore_item():
    data = request.get_json() or {}

    item = fs.find_recycle_bin_item_by_id(data.get("id"))
    if item is None:
        return jsonify({"success": False, "message": "Item not found in Recycle Bin!"}), 404

    result = fs.restore_single_item(
        item,
        data.get("destination_id")
    )
    return save_and_respond(result)



# 8. Restore all deleted items
@app.route("/api/restore-all", methods=["POST"])
def restore_all():
    data = request.get_json() or {}

    success, result = fs.restore_all_items(
        data.get("destination_id")
    )

    # Handle restoration failure
    if not success:
        return jsonify({
            "success": False,
            "message": result
        })

    # Save only if at least one item was restored
    if result["restored_count"] > 0:
        saved, message = fs.save_file_system()

        if not saved:
            return jsonify({
                "success": False,
                "message": message
            }), 500

    return jsonify({
        "success": True,
        "result": result
    })


# 9. Move file or folder
@app.route("/api/move", methods=["POST"])
def move_item():
    data = request.get_json() or {}

    source = fs.find_item_by_id(
        fs.root,
        data.get("id")
    )

    destination = fs.find_folder_by_id(
        fs.root,
        data.get("destination_id")
    )

    if source is None or destination is None:
        return jsonify({
            "success": False,
            "message": "Source or destination not found!"
        }), 404

    result = fs.move_item(source, destination)
    return save_and_respond(result)

# 10. Permanently delete an item
@app.route("/api/permanent-delete", methods=["POST"])
def permanent_delete():
    data = request.get_json() or {}

    item = fs.find_recycle_bin_item_by_id(data.get("id"))
    if item is None:
        return jsonify({"success": False, "message": "Item not found in Recycle Bin!"}), 404

    result = fs.permanently_delete_item(item)
    return save_and_respond(result)


# 11. Empty Recycle Bin
@app.route("/api/empty-recycle-bin", methods=["POST"])
def empty_bin():
    result = fs.empty_recycle_bin()
    saved, message = fs.save_file_system()

    if not saved:
        return jsonify({"success": False, "message": message}), 500

    return jsonify({
        "success": True,
        "result": result
    })


# 12. Storage information
@app.route("/api/storage", methods=["GET"])
def get_storage():
    return jsonify(fs.get_storage_info())


# 13. Movement history
@app.route("/api/movement-history", methods=["GET"])
def movement_history():
    return jsonify(fs.get_movement_history())


# 14. Recovery history
@app.route("/api/recovery-history", methods=["GET"])
def recovery_history():
    return jsonify(fs.get_recovery_history())

# Clear movement history
@app.route("/api/clear-movement-history", methods=["POST"])
def clear_movement_history():
    result = fs.clear_movement_history()
    return save_and_respond(result)


# Clear recovery history
@app.route("/api/clear-recovery-history", methods=["POST"])
def clear_recovery_history():
    result = fs.clear_recovery_history()
    return save_and_respond(result)


# 15. Display all paths
@app.route("/api/paths", methods=["GET"])
def get_paths():
    return jsonify(fs.get_all_paths())


if __name__ == "__main__":
    app.run(debug=False)
