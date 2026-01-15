# GOG Galaxy Library Export

![Status](https://img.shields.io/badge/Status-Stable-success?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)
![Tech](https://img.shields.io/badge/Stack-Python%20%7C%20SQLite%20%7C%20HTML5-purple?style=for-the-badge)

A lightweight tool that unchains your game library data. It extracts your entire collection directly from the local GOG Galaxy database and generates a beautiful, interactive, offline-ready HTML dashboard.

---

## ✨ Key Features

- **🔒 Zero-API & Private**: Reads directly from your local `galaxy-2.0.db`. No data leaves your machine.
- **⚡ No Dependencies**: Built with standard Python libraries only. No `pip install` required.
- **📊 Rich Metadata Extraction**:
  - Titles & Platforms (Steam, Epic, GOG, Xbox, etc.)
  - Playtime Tracking (Converted to hours)
  - Cover Art URLs
  - User Tags & OS Compatibility
- **🖥️ Interactive Dashboard**:
  - **Search & Filter**: Real-time filtering by Title, Platform, or Tags.
  - **Sortable Columns**: Order by playtime to see your most played games.
  - **Dark Mode**: Sleek, modern interface designed for large collections.
  - **Copy to Clipboard**: One-click text export of current filters.

## 🛠 Tech Stack

*   **Python 3:** Core logic (`sqlite3`, `json`, `html`).
*   **HTML5/CSS3/JS:** Frontend dashboard generation (Single File Output).

## 🚀 Usage

### 1. Prerequisites
*   Python 3.x installed on Windows.
*   GOG Galaxy 2.0 installed (standard path).

### 2. Execution
Download the script and run it via terminal:

```bash
python GOG-Galaxy-Export-HTML.py
```

### 3. View Results
The script will generate `GOG_Library_List.html` in the same directory. Open it with any modern web browser.

## ⚙️ Configuration

The script automatically looks for the database at the default Windows location:
> `C:\ProgramData\GOG.com\Galaxy\storage\galaxy-2.0.db`

If your installation uses a custom path, simply edit the `DB_PATH` variable at the top of the script:

```python
DB_PATH = r"D:\Custom\Path\To\galaxy-2.0.db"
```

---
**Note:** This is an unofficial tool and is not affiliated with GOG.com.
