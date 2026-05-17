import os
import shutil
import logging
from datetime import datetime
# -------------- LOGGING SETUP ---------------- #

logging.basicConfig(
    filename="logs.txt",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ---------------- FUNCTIONS ---------------- #

def rename_files(folder_path, prefix):
    try:
        files = os.listdir(folder_path)

        for index, file in enumerate(files, start=1):
            old_path = os.path.join(folder_path, file)

            if os.path.isfile(old_path):
                extension = os.path.splitext(file)[1]
                new_name = f"{prefix}_{index}{extension}"
                new_path = os.path.join(folder_path, new_name)

                os.rename(old_path, new_path)

                print(f"Renamed: {file} -> {new_name}")
                logging.info(f"Renamed: {file} -> {new_name}")

    except Exception as e:
        print("Error while renaming files:", e)
        logging.error(f"Rename Error: {e}")


def sort_files(folder_path):
    try:
        files = os.listdir(folder_path)

        for file in files:
            file_path = os.path.join(folder_path, file)

            if os.path.isfile(file_path):
                extension = os.path.splitext(file)[1][1:]

                if extension == "":
                    extension = "no_extension"

                extension_folder = os.path.join(folder_path, extension)

                if not os.path.exists(extension_folder):
                    os.makedirs(extension_folder)

                destination = os.path.join(extension_folder, file)

                shutil.move(file_path, destination)

                print(f"Moved: {file} -> {extension_folder}")
                logging.info(f"Moved: {file} -> {extension_folder}")

    except Exception as e:
        print("Error while sorting files:", e)
        logging.error(f"Sort Error: {e}")


def clean_empty_folders(folder_path):
    try:
        folders = os.listdir(folder_path)

        for folder in folders:
            folder_full_path = os.path.join(folder_path, folder)

            if os.path.isdir(folder_full_path):
                if not os.listdir(folder_full_path):
                    os.rmdir(folder_full_path)

                    print(f"Deleted empty folder: {folder}")
                    logging.info(f"Deleted empty folder: {folder}")

    except Exception as e:
        print("Error while cleaning folders:", e)
        logging.error(f"Cleanup Error: {e}")


# ---------------- MAIN MENU ---------------- #

def main():
    print("\n===== FILE AUTOMATION TOOL =====")

    folder_path = input("Enter folder path: ")

    if not os.path.exists(folder_path):
        print("Folder does not exist.")
        return

    print("\n1. Rename Files")
    print("2. Sort Files by Extension")
    print("3. Clean Empty Folders")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        prefix = input("Enter filename prefix: ")
        rename_files(folder_path, prefix)

    elif choice == "2":
        sort_files(folder_path)

    elif choice == "3":
        clean_empty_folders(folder_path)

    else:
        print("Invalid choice")


if __name__ == "__main__":
    main()
