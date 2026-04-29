from pathlib import Path
import shutil

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv"],
    "Music": [".mp3", ".wav"],
    "Archives": [".zip", ".rar", ".7z"],
    "Code": [".py", ".html", ".css", ".js"],
}

def get_category(file_path):
    for category, extensions in FILE_TYPES.items():
        if file_path.suffix.lower() in extensions:
            return category
    return "Others"

def organize_folder(folder_path):
    folder = Path(folder_path)

    if not folder.exists() or not folder.is_dir():
        print("Invalid folder path.")
        return

    for file in folder.iterdir():
        if file.is_file():
            category = get_category(file)
            new_folder = folder / category
            new_folder.mkdir(exist_ok=True)

            target = new_folder / file.name

            count = 1
            while target.exists():
                target = new_folder / f"{file.stem}_{count}{file.suffix}"
                count += 1

            shutil.move(str(file), str(target))
            print(f"Moved {file.name} → {category}")

if __name__ == "__main__":
    print("📂 File Organizer Started...\n")

    downloads = Path.home() / "Downloads"
    organize_folder(downloads)

    print("\n✅ Organization complete!")