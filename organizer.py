import shutil  # For moving files
from pathlib import Path  # For handling file paths

# --- STEP 1: DEFINE THE TARGET DIRECTORY ---
TARGET_DIRECTORY = Path.home() / "Desktop" / "demo-test"


# --- STEP 2: DEFINE THE "RULES" (Our Brain) ---

EXTENSIONS_MAP = {
    # Images
    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",
    ".gif": "Images",
    ".bmp": "Images",
    ".svg": "Images",

    # Videos
    ".mp4": "Videos",
    ".mov": "Videos",
    ".avi": "Videos",
    ".mkv": "Videos",

    # Documents
    ".pdf": "PDFs",
    ".docx": "Documents",
    ".doc": "Documents",
    ".pptx": "Presentations",
    ".xlsx": "Spreadsheets",
    ".txt": "Text-Files",

    # Archives
    ".zip": "Archives",
    ".rar": "Archives",
    ".7z": "Archives",

    # Add more 
}

# --- STEP 3: THE MAIN LOOP  ---

print(f"Starting to organize {TARGET_DIRECTORY}...")

OTHER_FOLDER_NAME = "Others"

# Loop 
for item in TARGET_DIRECTORY.iterdir():
    
    if item.is_file():
        
        file_extension = item.suffix.lower()
        
        if file_extension in EXTENSIONS_MAP:

            dest_folder_name = EXTENSIONS_MAP[file_extension]
            dest_folder_path = TARGET_DIRECTORY / dest_folder_name
        
        else:
           
            dest_folder_name = OTHER_FOLDER_NAME
            dest_folder_path = TARGET_DIRECTORY / OTHER_FOLDER_NAME

        
        dest_folder_path.mkdir(exist_ok=True)
        
        try:
            print(f"Moving {item.name} to {dest_folder_name}...")
            shutil.move(str(item), str(dest_folder_path))
        
        except shutil.Error as e:
            print(f"    ERROR: Could not move {item.name}. Reason: {e}")
        except PermissionError:
            print(f"    ERROR: Could not move {item.name}. File is currently in use.")
        except Exception as e:
            print(f"    ERROR: An unexpected error occurred with {item.name}. Reason: {e}")

print("...Organization complete!")