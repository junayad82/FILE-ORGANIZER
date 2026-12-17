from pathlib import Path
import shutil

TARGET_FOLDER = Path(r"c:\Users\1\Downloads")
FILE_CATEGORIES = {
    "Images": {".png", ".jpg", ".jpeg", ".gif", ".webp"},
    "Documents": {".doc", ".docx", ".txt", ".ppt", ".pptx"},
    "PDFs": {".pdf"},
    "Spreadsheets": {".csv", ".xls", ".xlsx"},
    "Python Files": {".py"},
    "Archives": {".zip", ".rar", ".7z"},
}


def get_category(file_path):
    """Return a category folder based on the file extension."""
    extension = file_path.suffix.lower()

    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category

    return "Other"


def organize_files(folder):
    """Move files into folders based on their extensions."""
    if not folder.exists():
        print(f"Folder not found: {folder}")
        return

    if not folder.is_dir():
        print("The selected path is not a folder.")
        return

    files = [item for item in folder.iterdir() if item.is_file()]

    if not files:
        print("No files found to organize.")
        return

    moved_count = 0

    for file_path in files:
        category = get_category(file_path)
        destination_folder = folder / category
        destination_folder.mkdir(exist_ok=True)

        destination = destination_folder / file_path.name

        # Avoid overwriting a file with the same name.
        if destination.exists():
            print(f"Skipped because the destination already exists: {file_path.name}")
            continue

        try:
            shutil.move(str(file_path), str(destination))
            print(f"Moved: {file_path.name} -> {category}")
            moved_count += 1
        except OSError as error:
            print(f"Could not move {file_path.name}: {error}")

    print(f"\nDone. Moved {moved_count} file(s).")


def main():
    print(f"Organizing files in: {TARGET_FOLDER}")
    confirm = input("Continue? (y/n): ").strip().lower()

    if confirm == "y":
        organize_files(TARGET_FOLDER)
    else:
        print("Cancelled.")


if __name__ == "__main__":
    main()
    