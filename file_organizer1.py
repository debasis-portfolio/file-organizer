import os
import shutil

# Define folders
FILE_TYPES = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif'],
    'Documents': ['.pdf', '.docx', '.txt', '.xlsx'],
    'Videos': ['.mp4', '.avi', '.mkv'],
    'Music': ['.mp3', '.wav'],
    'Archives': ['.zip', '.rar', '.tar'],
}

def organize_files(directory):
    for filename in os.listdir(directory):
        filepath = os.path.join(directory, filename)
        if os.path.isfile(filepath):
            ext = os.path.splitext(filename)[1].lower()
            moved = False
            for folder, extensions in FILE_TYPES.items():
                if ext in extensions:
                    folder_path = os.path.join(directory, folder)
                    os.makedirs(folder_path, exist_ok=True)
                    shutil.move(filepath, os.path.join(folder_path, filename))
                    moved = True
                    break
            if not moved:
                other_path = os.path.join(directory, "Others")
                os.makedirs(other_path, exist_ok=True)
                shutil.move(filepath, os.path.join(other_path, filename))

if __name__ == "__main__":
    target_dir = input("Enter the folder path to organize: ").strip()
    if os.path.isdir(target_dir):
        organize_files(target_dir)
        print("Files organized successfully.")
    else:
        print("Invalid path.")
