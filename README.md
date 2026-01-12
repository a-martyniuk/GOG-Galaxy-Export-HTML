# GOG Galaxy Export HTML

A Python script that extracts your GOG Galaxy game library and generates an interactive, offline-ready HTML dashboard.

## Features

- **Automated Extraction**: Reads directly from your local GOG Galaxy database (`galaxy-2.0.db`).
- **Rich Metadata**: Exports Game Title, Platform (Steam, Epic, GOG, etc.), OS Compatibility, Playtime, Tags, and Cover Art.
- **Interactive Dashboard**:
  - **List View**: Clean table layout.
  - **Sorting**: Sort by any column (Title, Time, etc.).
  - **Advanced Filtering**: Filter by specific text in any column.
  - **Copy to Clipboard**: Quickly copy your filtered list for sharing.
  - **Dark Mode**: Modern aesthetic.
- **No Dependencies**: Runs on standard Python 3. No external libraries (`pandas`, etc.) required.

## Requirements

- Windows OS (GOG Galaxy default installation path).
- Python 3.x.

## Usage

1.  Clone this repository.
2.  Run the script:
    ```bash
    python GOG-Galaxy-Export-HTML.py
    ```
3.  Open the generated file `GOG_Library_List.html` in your web browser.

## Configuration

The script assumes the default GOG Galaxy database location:
`C:\ProgramData\GOG.com\Galaxy\storage\galaxy-2.0.db`

If your installation is different, edit the `DB_PATH` variable in the script.

## Privacy Note

This script only reads your local database file to generate a static HTML report. It does not transmit any data to the internet.

## License

MIT
