let rootData = null;
let currentFolder = null;
let currentSection = "files";


// CONNECT TO FLASK BACKEND
async function api(url, method = "GET", body = null) {

    const options = { method };

    if (body !== null) {
        options.headers = {
            "Content-Type": "application/json"
        };

        options.body = JSON.stringify(body);
    }

    const response = await fetch(url, options);
    const data = await response.json();

    if (!response.ok || data.success === false) {
        throw new Error(data.message || "Request failed!");
    }

    return data;
}


// SHOW MESSAGE
function notify(message, success = true) {

    const box = document.getElementById("message");

    box.textContent = message;
    box.className = "message " + (success ? "success" : "error");

    setTimeout(() => {
        box.className = "message";
    }, 3500);
}


// FORMAT FILE SIZE
function formatSize(bytes) {

    bytes = Number(bytes) || 0;

    if (bytes < 1024) return bytes + " B";

    if (bytes < 1048576) {
        return (bytes / 1024).toFixed(2) + " KB";
    }

    return (bytes / 1048576).toFixed(2) + " MB";
}


// FIND FOLDER BY ID
function findFolder(node, id) {

    if (!id || node.id === id) return node;

    for (const child of node.children || []) {

        if (child.is_folder) {

            const found = findFolder(child, id);

            if (found) return found;
        }
    }

    return null;
}


// LOAD FILE SYSTEM
async function loadData() {

    try {

        const previousFolderId = currentFolder?.id;

        rootData = await api("/api/tree");

        currentFolder =
            findFolder(rootData, previousFolderId) || rootData;

        updateStorage();
        renderFiles();

    } catch (error) {

        notify(error.message, false);
    }
}


// UPDATE STORAGE INFORMATION

async function updateStorage() {

    if (!rootData) return;

    let files = 0;
    let folders = 0;

    function count(node) {

        if (node.is_folder) folders++;
        else files++;

        for (const child of node.children || []) {
            count(child);
        }
    }

    count(rootData);

    document.getElementById("totalFiles").textContent = files;
    document.getElementById("totalFolders").textContent = folders;

    try {

        const data = await api("/api/storage");

        document.getElementById("totalSize").textContent =
            formatSize(data.total_size);

    } catch (error) {

        document.getElementById("totalSize").textContent =
            formatSize(rootData.size);
    }
}



// DISPLAY FILES AND FOLDERS
function renderFiles(items = null) {

    const folder = currentFolder || rootData;

    if (!folder) return;

    const rows = items || folder.children || [];

    const tbody = document.getElementById("fileTable");

    document.getElementById("breadcrumb").textContent = folder.path;
    document.getElementById("pageTitle").textContent = "My Files";

    document.getElementById("fileToolbar").style.display = "flex";
    document.getElementById("recycleToolbar").style.display = "none";
    document.getElementById("activityContent").innerHTML = "";

    tbody.innerHTML = "";

    if (!rows.length) {

        tbody.innerHTML =
            '<tr><td colspan="5" class="empty">This folder is empty.</td></tr>';

        return;
    }

    rows.forEach(item => {

        const tr = document.createElement("tr");

        const name = document.createElement("span");

        name.className = "item-name";
        name.textContent =
            (item.is_folder ? "📁 " : "📄 ") + item.name;

        if (item.is_folder) {

            name.onclick = () => {

                currentFolder = item;
                renderFiles();
            };
        }

        const nameCell = document.createElement("td");
        nameCell.appendChild(name);

        const typeCell = document.createElement("td");

        typeCell.textContent =
            item.is_folder ? "Folder" : (item.extension || "File");

        const sizeCell = document.createElement("td");
        sizeCell.textContent = formatSize(item.size);

        const dateCell = document.createElement("td");
        dateCell.textContent = item.creation_date;

        const actions = document.createElement("td");

        actions.innerHTML = `
            <button class="small-btn" data-action="rename">Rename</button>
            <button class="small-btn" data-action="move">Move</button>
            <button class="small-btn" data-action="delete">Delete</button>
        `;

        actions.querySelector('[data-action="rename"]').onclick =
            () => renameItem(item);

        actions.querySelector('[data-action="move"]').onclick =
            () => moveItem(item);

        actions.querySelector('[data-action="delete"]').onclick =
            () => deleteItem(item);

        tr.append(
            nameCell,
            typeCell,
            sizeCell,
            dateCell,
            actions
        );

        tbody.appendChild(tr);
    });
}


// CREATE FOLDER
async function createFolder() {

    const name = prompt("Enter folder name:");

    if (!name) return;

    try {

        const result = await api(
            "/api/create-folder",
            "POST",
            {
                parent_id: currentFolder.id,
                name: name
            }
        );

        notify(result.message);

        await loadData();

    } catch (error) {

        notify(error.message, false);
    }
}


// CREATE FILE
async function createFile() {

    const name = prompt("Enter file name (example: notes.txt):");

    if (!name) return;

    const size = prompt("Enter file size in bytes:", "1024");

    if (size === null) return;

    try {

        const result = await api(
            "/api/create-file",
            "POST",
            {
                parent_id: currentFolder.id,
                name: name,
                size: Number(size)
            }
        );

        notify(result.message);

        await loadData();

    } catch (error) {

        notify(error.message, false);
    }
}


// RENAME ITEM
async function renameItem(item) {

    const name = prompt("Enter new name:", item.name);

    if (!name || name === item.name) return;

    try {

        const result = await api(
            "/api/rename",
            "POST",
            {
                id: item.id,
                name: name
            }
        );

        notify(result.message);

        await loadData();

    } catch (error) {

        notify(error.message, false);
    }
}


// DELETE ITEM
async function deleteItem(item) {

    if (!confirm("Move " + item.name + " to Recycle Bin?")) return;

    try {

        const result = await api(
            "/api/delete",
            "POST",
            {
                id: item.id
            }
        );

        notify(result.message);

        await loadData();

    } catch (error) {

        notify(error.message, false);
    }
}


// MOVE ITEM

// MOVE ITEM
async function moveItem(item) {

    // Collect all available folders
    const folders = [];

    function collectFolders(node) {

        if (!node || !node.is_folder) return;

        // Do not allow moving a folder into itself
        // or one of its own child folders.
        if (item.is_folder && node.id === item.id) return;

        folders.push(node);

        for (const child of node.children || []) {
            if (child.is_folder) {
                collectFolders(child);
            }
        }
    }

    collectFolders(rootData);

    // Create popup overlay
    const overlay = document.createElement("div");

    overlay.style.cssText = `
        position: fixed;
        inset: 0;
        background: rgba(0,0,0,0.6);
        display: flex;
        justify-content: center;
        align-items: center;
        z-index: 9999;
    `;

    // Create popup box
    const popup = document.createElement("div");

    popup.style.cssText = `
        background: white;
        color: #222;
        padding: 25px;
        border-radius: 12px;
        width: 320px;
        max-width: 90%;
    `;

    const heading = document.createElement("h3");
    heading.textContent = "Move " + item.name;

    const description = document.createElement("p");
    description.textContent = "Select destination folder:";

    const select = document.createElement("select");

    select.style.cssText = `
        width: 100%;
        padding: 10px;
        margin: 12px 0;
    `;

    folders.forEach(folder => {

        const option = document.createElement("option");

        option.value = folder.id;
        option.textContent = folder.path || folder.name;

        select.appendChild(option);
    });

    const moveButton = document.createElement("button");
    moveButton.textContent = "Move";

    const cancelButton = document.createElement("button");
    cancelButton.textContent = "Cancel";

    moveButton.style.marginRight = "10px";

    popup.append(
        heading,
        description,
        select,
        moveButton,
        cancelButton
    );

    overlay.appendChild(popup);
    document.body.appendChild(overlay);

    // Cancel button
    cancelButton.onclick = () => {
        overlay.remove();
    };

    // Move button
    moveButton.onclick = async () => {

        const destinationId = select.value;

        if (!destinationId) {
            notify("Please select a destination folder!", false);
            return;
        }

        try {

            const result = await api(
                "/api/move",
                "POST",
                {
                    id: item.id,
                    destination_id: destinationId
                }
            );

            overlay.remove();

            notify(result.message);

            await loadData();

        } catch (error) {

            notify(error.message, false);
        }
    };
}



// GO BACK TO PARENT FOLDER
function goBack() {

    if (!currentFolder || currentFolder.id === rootData.id) return;

    const pathParts = currentFolder.path.split("/");

    pathParts.pop();

    const parentPath = pathParts.join("/");

    function findByPath(node) {

        if (node.path === parentPath) return node;

        for (const child of node.children || []) {

            const result = findByPath(child);

            if (result) return result;
        }

        return null;
    }

    currentFolder = findByPath(rootData) || rootData;

    renderFiles();
}



// CHANGE SIDEBAR SECTION
async function showSection(section, button) {

    currentSection = section;

    // Update active sidebar button
    document.querySelectorAll(".nav-btn").forEach(btn => {
        btn.classList.remove("active");
    });

    if (button) {
        button.classList.add("active");
    }

    // Clear search input
    document.getElementById("searchInput").value = "";

    // Show only the selected section
    document.getElementById("filesSection").style.display =
        section === "files" ? "block" : "none";

    document.getElementById("recycleSection").style.display =
        section === "recycle" ? "block" : "none";

    document.getElementById("activitySection").style.display =
        section === "activity" ? "block" : "none";

    // Load selected section
    if (section === "files") {
        currentFolder = rootData;
        renderFiles();
    }

    else if (section === "recycle") {
        await showRecycleBin();
    }

    else if (section === "activity") {
        await showActivity();
    }
}



// ESCAPE HTML
function escapeHTML(value) {

    return String(value).replace(/[&<>"']/g, char => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;"
    })[char]);
}



// DISPLAY AND SEARCH RECYCLE BIN
async function showRecycleBin(query = "") {

    try {

        const items = await api("/api/recycle-bin");

        query = query.toLowerCase().trim();

        // Filter deleted items
        const filteredItems = items.filter(item => {

            const searchableText = [
                item.name,
                item.original_path,
                item.type
            ].join(" ").toLowerCase();

            return searchableText.includes(query);
        });

        document.getElementById("pageTitle").textContent = "Recycle Bin";

        const container = document.getElementById("recycleContent");

        container.innerHTML = "";

        if (!filteredItems.length) {

            container.innerHTML =
                '<p class="empty">No matching deleted items found.</p>';

            return;
        }

        const table = document.createElement("div");
        table.className = "table-wrap";

        table.innerHTML = `
            <table>
                <thead>
                    <tr>
                        <th>Name</th>
                        <th>Type</th>
                        <th>Size</th>
                        <th>Original Path</th>
                        <th>Actions</th>
                    </tr>
                </thead>
                <tbody id="recycleTable"></tbody>
            </table>
        `;

        container.appendChild(table);

        const tbody = table.querySelector("#recycleTable");

        filteredItems.forEach(item => {

            const tr = document.createElement("tr");

            tr.innerHTML = `
                <td>🗑️ ${escapeHTML(item.name || "Deleted item")}</td>
                <td>${item.is_folder ? "Folder" : "File"}</td>
                <td>${formatSize(item.size)}</td>
                <td>${escapeHTML(item.original_path || "-")}</td>
                <td>
                    <button class="small-btn" data-action="restore">
                        Restore
                    </button>

                    <button class="small-btn" data-action="permanent">
                        Delete Forever
                    </button>
                </td>
            `;

            tr.querySelector('[data-action="restore"]').onclick =
                () => restoreItem(item);

            tr.querySelector('[data-action="permanent"]').onclick =
                () => permanentDelete(item);

            tbody.appendChild(tr);
        });

    } catch (error) {

        notify(error.message, false);
    }
}




// RESTORE ONE ITEM
async function restoreItem(item) {

    try {

        const result = await api(
            "/api/restore",
            "POST",
            {
                id: item.id
            }
        );

        notify(result.message);

        await loadData();
        await showRecycleBin();

    } catch (error) {

        notify(error.message, false);
    }
}


// RESTORE ALL ITEMS
async function restoreAll() {

    if (!confirm("Restore all deleted items?")) return;

    try {

        const result = await api(
            "/api/restore-all",
            "POST",
            {}
        );

        notify("Restored: " + result.result.restored_count);

        await loadData();
        await showRecycleBin();

    } catch (error) {

        notify(error.message, false);
    }
}


// PERMANENTLY DELETE ITEM
async function permanentDelete(item) {

    if (!confirm("Permanently delete this item?")) return;

    try {

        const result = await api(
            "/api/permanent-delete",
            "POST",
            {
                id: item.id
            }
        );

        notify(result.message);

        await showRecycleBin();

    } catch (error) {

        notify(error.message, false);
    }
}


// EMPTY RECYCLE BIN
async function emptyBin() {

    if (!confirm("Permanently delete everything in Recycle Bin?")) return;

    try {

        await api(
            "/api/empty-recycle-bin",
            "POST",
            {}
        );

        notify("Recycle Bin emptied successfully!");

        await showRecycleBin();

    } catch (error) {

        notify(error.message, false);
    }
}


// ACTIVITY HISTORY


// DISPLAY AND SEARCH ACTIVITY HISTORY
async function showActivity(query = "") {

    const container = document.getElementById("activityContent");

    try {

        const movement = await api("/api/movement-history");
        const recovery = await api("/api/recovery-history");

        query = query.toLowerCase().trim();

        // Filter movement history
        const filteredMovement = movement.filter(entry =>
            entry.toLowerCase().includes(query)
        );

        // Filter recovery history
        const filteredRecovery = recovery.filter(entry => {

            const searchableText = [
                entry.name,
                entry.restored_to,
                entry.recovery_type,
                entry.date
            ].join(" ").toLowerCase();

            return searchableText.includes(query);
        });

        let html = "<h3>Movement History</h3>";

        if (!filteredMovement.length) {

            html += "<p>No matching movement history found.</p>";

        } else {

            filteredMovement.forEach(entry => {

                const parts = entry.split(" | ");

                const date = parts[0] || "-";
                const name = parts[1] || "Item";
                const paths = (parts[2] || "").split(" -> ");

                const from = paths[0] || "-";
                const to = paths[1] || "-";

                html += `
                    <div class="activity-card">
                        <h4>${escapeHTML(name)} moved</h4>
                        <p><strong>From:</strong> ${escapeHTML(from)}</p>
                        <p><strong>To:</strong> ${escapeHTML(to)}</p>
                        <small>Date: ${escapeHTML(date)}</small>
                    </div>
                `;
            });
        }

        html += "<h3>Recovery History</h3>";

        if (!filteredRecovery.length) {

            html += "<p>No matching recovery history found.</p>";

        } else {

            filteredRecovery.forEach(entry => {

                html += `
                    <div class="activity-card">
                        <h4>${escapeHTML(entry.name || "Item")} restored</h4>
                        <p><strong>Restored to:</strong> ${escapeHTML(entry.restored_to || "-")}</p>
                        <p><strong>Recovery type:</strong> ${escapeHTML(entry.recovery_type || "-")}</p>
                        <small>Date: ${escapeHTML(entry.date || "-")}</small>
                    </div>
                `;
            });
        }

        container.innerHTML = html;

    } catch (error) {

        container.innerHTML = "<p>Unable to load activity history.</p>";
        notify(error.message, false);
    }
}





// SEARCH FILES AND FOLDERS

// SEARCH FILES, RECYCLE BIN AND ACTIVITY HISTORY
async function searchItems() {

    const query = document.getElementById("searchInput")
        .value.toLowerCase().trim();

    // Search in My Files
    if (currentSection === "files") {

        if (!query) {
            renderFiles();
            return;
        }

        const results = [];

        function search(node) {

            for (const child of node.children || []) {

                if (child.name.toLowerCase().includes(query)) {
                    results.push(child);
                }

                if (child.is_folder) {
                    search(child);
                }
            }
        }

        search(rootData);
        renderFiles(results);
    }

    // Search in Recycle Bin
    else if (currentSection === "recycle") {
        await showRecycleBin(query);
    }

    // Search in Activity History
    else if (currentSection === "activity") {
        await showActivity(query);
    }
}



// INITIAL LOAD
document.addEventListener("DOMContentLoaded", () => {
    loadData();
});

// Clear movement history
async function clearMovementHistory() {
    if (!confirm("Are you sure you want to clear Movement History?")) {
        return;
    }

    try {
        const result = await api("/api/clear-movement-history", "POST", {});
        notify(result.message);
        await showActivity();
    } catch (error) {
        notify(error.message, false);
    }
}


// Clear recovery history
async function clearRecoveryHistory() {
    if (!confirm("Are you sure you want to clear Recovery History?")) {
        return;
    }

    try {
        const result = await api("/api/clear-recovery-history", "POST", {});
        notify(result.message);
        await showActivity();
    } catch (error) {
        notify(error.message, false);
    }
}