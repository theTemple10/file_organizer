import os
import shutil
from datetime import datetime

# Folder to organize
TARGET_FOLDER = "sample_files"

# File type mapping
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".csv"],
    "Videos": [".mp4", ".avi", ".mkv", ".mov", ],
    "Applications": [".exe", ".msi"],
    "Others": []
}

def organize_files():
    for filename in os.listdir(TARGET_FOLDER):
        file_path = os.path.join(TARGET_FOLDER, filename)

        if os.path.isfile(file_path):
            file_ext = os.path.splitext(filename)[1].lower()
            moved = False

            for folder, extensions in FILE_TYPES.items():
                if file_ext in extensions:
                    move_file(file_path, folder)
                    moved = True
                    break

            if not moved:
                move_file(file_path, "Others")

def move_file(file_path, folder_name):
    folder_path = os.path.join(TARGET_FOLDER, folder_name)
    os.makedirs(folder_path, exist_ok=True)
    base_name = os.path.basename(file_path)
    name, ext = os.path.splitext(base_name)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    new_name = f"{name}_{timestamp}{ext}"
    new_path = os.path.join(folder_path, new_name)

    shutil.move(file_path, new_path)
    print(f"Moved: {base_name} -> {folder_name}/") 

if __name__ == "__main__":
    organize_files()
    print("File  orgainzation complete.")