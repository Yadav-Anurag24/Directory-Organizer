## Directory Organizer 🧹

A simple but powerful Python script to automatically organize files in a directory (like your "Downloads" folder) by moving them into subfolders based on their file type.

This project was built as part of a CA (Course Assessment).

# 🚀 Features
Automatic Sorting: Scans a target directory and sorts all files.

Smart Categorization: Uses a customizable map to sort files into folders like Images, PDFs, Videos, Archives, etc.

"Others" Folder: Any file type not in the rules is neatly moved to an "Others" folder, leaving your main directory completely clean.

Safe & Robust:

Automatically creates destination folders if they don't exist.

Includes exception handling to safely skip files that are in use (e.g., an open document) without crashing the script.

# 🛠️ How It Works
The script performs the following steps:

Reads Configuration: It looks at the TARGET_DIRECTORY variable and the EXTENSIONS_MAP dictionary.

Scans Folder: It iterates through every file in the TARGET_DIRECTORY.

Checks Rules: For each file, it checks its extension (e.g., .pdf).

If a rule exists (e.g., .pdf maps to PDFs), it sets the destination to the PDFs folder.

If no rule exists, it sets the destination to the "Others" folder.

Organizes: It creates the destination folder (if needed) and then moves the file into it.

# 🏃 How to Use
1. Requirements
Python 3.x (This script uses the built-in pathlib and shutil libraries, so no external packages are needed.)

2. Configuration
Before running, you must configure the script:

Open the organizer.py file.

Set your target folder: Change the TARGET_DIRECTORY variable to the folder you want to clean up.

Python

# === !! IMPORTANT !! ===
# Set this to the folder you want to organize
TARGET_DIRECTORY = Path.home() / "Desktop" / "test_organizer"

# Example for your main Downloads folder:
# TARGET_DIRECTORY = Path.home() / "Downloads"
Customize your rules (Optional): You can add or change the rules in the EXTENSIONS_MAP dictionary to sort files however you like.

Python

EXTENSIONS_MAP = {
    ".jpg": "Images",
    ".png": "Images",
    ".pdf": "PDFs",
    ".zip": "Archives",
    # Add your own rules here
    ".py": "Python-Scripts"
}
3. Run the Script
Once configured, run the script from your terminal:

Bash

python organizer.py
The script will print its progress and let you know when it's complete.

#   ⚠️ Important Note
This script uses shutil.move(), which permanently moves your files. This action cannot be undone by the script.

It is highly recommended to test the script on a test folder (as shown in the default TARGET_DIRECTORY path) before running it on your main Downloads or Documents folder.