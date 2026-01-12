import sqlite3
import os
import json
import html
import datetime

DB_PATH = r"C:\ProgramData\GOG.com\Galaxy\storage\galaxy-2.0.db"
OUTPUT_FILE = r"d:\projects\GOG-Galaxy-Export-HTML\GOG_Library_List.html"

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>GOG Galaxy Library Export</title>
    <style>
        :root {
            --bg-color: #121212;
            --table-bg: #1e1e1e;
            --header-bg: #2a2a2a;
            --text-primary: #e0e0e0;
            --text-secondary: #a0a0a0;
            --accent: #8e44ad;
            --border: #333;
            --input-bg: #181818;
        }
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background-color: var(--bg-color);
            color: var(--text-primary);
            margin: 0;
            padding: 20px;
        }
        h1 { text-align: center; margin-bottom: 5px; color: #fff; }
        .last-updated { text-align: center; font-size: 12px; color: var(--text-secondary); margin-bottom: 20px; }
        
        .controls {
            max-width: 1400px;
            margin: 0 auto 20px auto;
            display: flex;
            gap: 15px;
            justify-content: flex-end;
            align-items: center;
        }
        
        button#copyBtn {
            padding: 8px 16px;
            border-radius: 20px;
            border: none;
            background: var(--accent);
            color: white;
            font-weight: bold;
            cursor: pointer;
            transition: background 0.2s;
            box-shadow: 0 4px 6px rgba(0,0,0,0.3);
            font-size: 14px;
        }
        button#copyBtn:hover { background: #9b59b6; }

        .container {
            max-width: 1400px;
            margin: 0 auto;
            overflow-x: auto;
            box-shadow: 0 4px 10px rgba(0,0,0,0.5);
            border-radius: 10px;
            background: var(--table-bg);
            padding-bottom: 10px;
        }

        table {
            width: 100%;
            border-collapse: collapse;
            text-align: left;
        }

        th, td {
            padding: 12px 15px;
            border-bottom: 1px solid var(--border);
            vertical-align: middle;
        }

        th {
            background-color: var(--header-bg);
            color: #fff;
            position: sticky;
            top: 0;
            z-index: 10;
            cursor: pointer;
            user-select: none;
        }
        
        th:hover { background-color: #333; }
        
        th.sort-asc::after { content: " ▲"; font-size: 10px; }
        th.sort-desc::after { content: " ▼"; font-size: 10px; }

        .filter-row th {
            background-color: var(--table-bg);
            padding: 5px 15px 10px 15px;
            border-bottom: 2px solid var(--border);
        }

        .filter-input {
            width: 100%;
            padding: 6px;
            border-radius: 4px;
            border: 1px solid var(--border);
            background: var(--input-bg);
            color: #fff;
            font-size: 13px;
            box-sizing: border-box;
        }
        
        .filter-input:focus {
            border-color: var(--accent);
            outline: none;
        }

        tr:hover { background-color: #252525; }

        .cover-img {
            width: 45px;
            height: 60px;
            object-fit: cover;
            border-radius: 4px;
            background: #333;
        }
        
        .platform-badge {
            display: inline-block;
            padding: 2px 8px;
            border-radius: 12px;
            background: #333;
            font-size: 12px;
            font-weight: bold;
            color: #ccc;
            text-transform: capitalize;
        }
        
        .tag {
            display: inline-block;
            background: rgba(142, 68, 173, 0.2);
            color: #d2b4de;
            padding: 2px 6px;
            border-radius: 4px;
            font-size: 11px;
            margin: 1px;
            white-space: nowrap;
        }

        .meta-text {
            color: var(--text-secondary);
            font-size: 13px;
            white-space: nowrap;
        }
        
        /* Specific column widths */
        th:nth-child(1) { width: 60px; pointer-events: none; } /* Cover */
        th:nth-child(2) { width: 30%; } /* Title */
        th:nth-child(3) { width: 10%; } /* Platform */
        th:nth-child(4) { width: 15%; } /* OS */
        th:nth-child(5) { width: 10%; } /* Time */
        th:nth-child(6) { width: 30%; } /* Tags */

    </style>
</head>
<body>

    <h1>My Game Collection (<span id="count">0</span>)</h1>
    <div class="last-updated">Last Updated: {last_updated}</div>
    
    <div class="controls">
        <button id="copyBtn" onclick="copyToClipboard()">Copy List to Clipboard</button>
    </div>

    <div class="container">
        <table id="gameTable">
            <thead>
                <tr>
                    <th onclick="sortTable(0)">Cover</th>
                    <th onclick="sortTable(1)">Title</th>
                    <th onclick="sortTable(2)">Platform</th>
                    <th onclick="sortTable(3)">OS</th>
                    <th onclick="sortTable(4, true)">Playtime</th>
                    <th onclick="sortTable(5)">Tags</th>
                </tr>
                <tr class="filter-row">
                    <th></th>
                    <th><input type="text" class="filter-input" placeholder="Filter Title..." onkeyup="filterTable(1)"></th>
                    <th><input type="text" class="filter-input" placeholder="Filter Platform..." onkeyup="filterTable(2)"></th>
                    <th><input type="text" class="filter-input" placeholder="Filter OS..." onkeyup="filterTable(3)"></th>
                    <th><input type="text" class="filter-input" placeholder="Filter Time..." onkeyup="filterTable(4)"></th>
                    <th><input type="text" class="filter-input" placeholder="Filter Tags..." onkeyup="filterTable(5)"></th>
                </tr>
            </thead>
            <tbody id="tableBody">
                <!-- Rows injected here -->
                {table_rows}
            </tbody>
        </table>
    </div>

    <script>
        // Init count
        function updateCount() {
            const tr = document.getElementById('tableBody').getElementsByTagName('tr');
            let visible = 0;
            for(let i=0; i<tr.length; i++){
                if(tr[i].style.display !== 'none') visible++;
            }
            document.getElementById('count').innerText = visible;
        }
        
        // Filtering
        function filterTable(colIndex) {
            const input = document.getElementsByClassName('filter-input')[colIndex-1]; // -1 because col 0 is cover (no filter)
            const filter = input.value.toLowerCase();
            const table = document.getElementById('tableBody');
            const tr = table.getElementsByTagName('tr');

            for (let i = 0; i < tr.length; i++) {
                // Check ALL filters
                let isVisible = true;
                const filters = document.getElementsByClassName('filter-input');
                
                for(let j=0; j<filters.length; j++) {
                    const fVal = filters[j].value.toLowerCase();
                    if(fVal) {
                        // Respective data column is j+1
                        const td = tr[i].getElementsByTagName('td')[j+1];
                        if(td) {
                            const txtValue = td.textContent || td.innerText;
                            if(txtValue.toLowerCase().indexOf(fVal) === -1) {
                                isVisible = false;
                                break;
                            }
                        }
                    }
                }
                tr[i].style.display = isVisible ? "" : "none";
            }
            updateCount();
        }

        // Sorting
        let sortDir = {}; // track sort direction per column
        
        function sortTable(n, isNumeric=false) {
            const table = document.getElementById("gameTable");
            let switching = true;
            let dir = sortDir[n] === 'asc' ? 'desc' : 'asc';
            sortDir[n] = dir;
            
            // Update Headers
            const headers = table.getElementsByTagName("th");
            for(let h of headers) h.classList.remove("sort-asc", "sort-desc");
            headers[n].classList.add(dir === 'asc' ? 'sort-asc' : 'sort-desc');

            let shouldSwitch, i, x, y;
            let rows = table.rows;
            // rows 0 is header, 1 is filters. body starts at 2? NO.
            // Using tBody for sorting content
            const tbody = document.getElementById('tableBody');
            rows = tbody.getElementsByTagName('tr');

            // Bubble sort for simplicity (or Array.sort)
            // Lets convert to array to sort
            let rowsArray = Array.from(rows);
            
            rowsArray.sort((a, b) => {
                let x = a.getElementsByTagName("td")[n];
                let y = b.getElementsByTagName("td")[n];
                let xVal = x.textContent || x.innerText;
                let yVal = y.textContent || y.innerText;

                if(isNumeric) {
                    // Extract number from string like "5.5 hrs"
                    let xNum = parseFloat(xVal) || 0;
                    let yNum = parseFloat(yVal) || 0;
                    return dir === 'asc' ? xNum - yNum : yNum - xNum;
                } else {
                    return dir === 'asc' ? xVal.localeCompare(yVal) : yVal.localeCompare(xVal);
                }
            });

            // Reattach sorted rows
            for(let row of rowsArray) {
                tbody.appendChild(row);
            }
        }

        function copyToClipboard() {
            const table = document.getElementById('tableBody');
            const tr = table.getElementsByTagName('tr');
            let textToCopy = "";

            for (let i = 0; i < tr.length; i++) {
                if (tr[i].style.display !== "none") {
                    const tds = tr[i].getElementsByTagName('td');
                    const title = tds[1].innerText;
                    const platform = tds[2].innerText;
                    textToCopy += `${title} - ${platform}\\n`;
                }
            }

            navigator.clipboard.writeText(textToCopy).then(() => {
                const btn = document.getElementById('copyBtn');
                const originalText = btn.innerText;
                btn.innerText = "Copied!";
                btn.style.background = "#27ae60";
                setTimeout(() => {
                    btn.innerText = originalText;
                    btn.style.background = "";
                }, 2000);
            }).catch(err => {
                alert("Failed to copy.");
            });
        }
        
        updateCount();
    </script>
</body>
</html>
"""

def main():
    if not os.path.exists(DB_PATH):
        print(f"Database not found at: {DB_PATH}")
        return

    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        # 1. Load Playtime
        playtimes = {} 
        try:
            cursor.execute("SELECT releaseKey, minutesInGame FROM GameTimes")
            for row in cursor.fetchall():
                playtimes[row[0]] = row[1]
        except:
            pass

        # 2. Fetch Data
        games_data = {}
        target_types = (954, 837, 838, 744, 746, 834)
        query = f"SELECT releaseKey, gamePieceTypeId, value FROM GamePieces WHERE gamePieceTypeId IN {target_types}"
        cursor.execute(query)

        for release_key, type_id, value in cursor.fetchall():
            if release_key not in games_data:
                games_data[release_key] = {'titles': [], 'os': set(), 'tags': set(), 'cover': None}
            
            try:
                data = json.loads(value)
                if type_id in (954, 837):
                    t = data.get('title')
                    if t: games_data[release_key]['titles'].append(t)
                
                if type_id in (838, 744):
                    for s in data.get('supported', []):
                        if s.get('name'): games_data[release_key]['os'].add(s.get('name'))

                if type_id == 746:
                    for tag in data.get('tags', []):
                        if tag.get('name'): games_data[release_key]['tags'].add(tag.get('name'))
                                
                if type_id == 834:
                    c = data.get('verticalCover')
                    if c: games_data[release_key]['cover'] = c

            except:
                continue

        # 3. Generate HTML Rows
        rows_html = ""
        sorted_keys = sorted(games_data.keys(), key=lambda k: (games_data[k]['titles'][0] if games_data[k]['titles'] else "z").lower())

        count = 0
        for key in sorted_keys:
            data = games_data[key]
            title = data['titles'][0] if data['titles'] else "Unknown"
            if title == "Unknown": continue 

            cover_url = data['cover']
            os_list = ", ".join(sorted(list(data['os']))) or "-"
            
            # Use ALL tags, no truncation
            tags_list = sorted(list(data['tags']))
            
            minutes = playtimes.get(key, 0)
            hours = round(minutes / 60, 1)
            time_str = f"{hours} hrs" if minutes > 0 else "-"
            
            platform = key.split("_")[0] if "_" in key else "GOG"

            # Build Tags HTML
            tags_html = "".join([f'<span class="tag">{html.escape(t)}</span>' for t in tags_list])

            # Build Image HTML
            if cover_url:
                img_html = f'<img src="{cover_url}" class="cover-img" loading="lazy" alt="Cover">'
            else:
                img_html = '<div class="cover-img" style="display:flex;align-items:center;justify-content:center;color:#555;font-size:10px;">No IMG</div>'

            row = f"""
            <tr>
                <td>{img_html}</td>
                <td><strong>{html.escape(title)}</strong></td>
                <td><span class="platform-badge">{platform}</span></td>
                <td class="meta-text">{os_list}</td>
                <td class="meta-text">{time_str}</td>
                <td>{tags_html}</td>
            </tr>
            """
            rows_html += row
            count += 1

        # 4. Fill Template
        update_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        final_html = HTML_TEMPLATE.replace("{table_rows}", rows_html).replace("{last_updated}", update_time)
        
        with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
            f.write(final_html)
            
        print(f"Exported {count} games to {OUTPUT_FILE}")
        conn.close()

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
