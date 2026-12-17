# Python File Organizer

A beginner-friendly Python script that organizes files into folders based on their file extensions.

## Features

- Groups images, documents, PDFs, spreadsheets, Python files, and archives
- Moves unknown file types into an `Other` folder
- Skips files when a file with the same name already exists
- Asks for confirmation before organizing

## Requirements

- Python 3
- No external packages required

## Setup

1. Download or clone this repository.
2. Open `file_organizer.py`.
3. Set `TARGET_FOLDER` to the folder you want to organize.

Example:

```python
TARGET_FOLDER = Path(r"C:\Users\YourName\Desktop\FilesToOrganize")

python file_organizer.py

Type y when prompted to organize the files.
