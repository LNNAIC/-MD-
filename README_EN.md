# MD File Date Filter

A lightweight Windows desktop tool for recursively scanning `.md` files across multiple folders and filtering them by **creation date** or **modification date**.

## ✨ Features

- **Multi-folder Scanning** — Supports up to 3 folder paths with individual checkboxes to enable/disable each
- **Date Filtering** — Match `.md` files by creation date (Birth) or modification date (Modify)
- **Built-in Calendar** — A calendar picker dialog for quick date selection
- **Recursive Scan** — Automatically traverses all subdirectories — no need to manually expand folders
- **Copyable Results** — Results are displayed in a text area that supports direct selection and copying
- **Config Persistence** — Folder paths and checkbox states are automatically saved and restored on next launch
- **Standalone EXE** — Pre-packaged as a single `.exe` file — no Python installation required

## 🖼️ Screenshot

![screenshot](readme_image/show_case.png)

## 📦 Quick Start

### Option 1: Run the EXE (Recommended)

Download the latest EXE from the [Releases](https://github.com/LNNAIC/MD_File_Date_Filter/releases) page, double-click to run.

### Option 2: Run from Source

**Requirements:**
- Python 3.10+
- PySide6

```bash
pip install pyside6
python md_date_filter.py
```

## 🔧 Usage

1. Enter (or select via the "选择文件夹" / Browse button) up to 3 folder paths to scan
2. Check the boxes next to the folders you want to scan
3. Set the filter date using the date input field or the calendar button (📅)
4. Click "✓ 确定" (Confirm) to start scanning
5. Results appear in the text area below, showing file paths and matching timestamps (Birth/Modify)

## 🛠️ Build from Source

To package as a standalone EXE:

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name "MD File Date Filter" md_date_filter.py
```

The output executable will be in the `dist/` directory.

## 📄 Configuration

The program automatically saves configuration to `Documents/md_date_filter_config.json`, including:
- Path of each folder slot
- Checked state of each folder slot

## 🗂️ Project Structure

```
MD_get_local_file_info/
├── md_date_filter.py           # Main program source
├── note.md                     # Dev notes
├── dist/
│   └── MD文件日期筛选器v1.1.exe   # Packaged executable
├── build/                      # PyInstaller intermediate files
├── README.md                   # Chinese README
└── README_EN.md                # English README (this file)
```

## 📝 Tech Stack

- **Python 3** — Core language
- **PySide6** — Qt for Python GUI framework
- **PyInstaller** — Standalone EXE packaging

## 📃 License

MIT License

Copyright (c) 2025

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
