import os
import zipfile

# -------------------------
# Folders to Backup
# -------------------------
# You can edit this list as needed (e.g., Documents, Desktop, Downloads)
FOLDERS_TO_BACKUP = [
    os.path.expanduser("~/Documents"),
    os.path.expanduser("~/Desktop"),
    os.path.expanduser("~/Downloads")
]

# -------------------------
# Create a Zip Backup
# -------------------------
def zip_folders(output_path: str, folders: list = None):
    """
    Zip specified folders into a single backup zip.
    """
    if folders is None:
        folders = FOLDERS_TO_BACKUP

    with zipfile.ZipFile(output_path, "w", zipfile.ZIP_DEFLATED) as zipf:
        for folder in folders:
            if os.path.exists(folder):
                for root, _, files in os.walk(folder):
                    for file in files:
                        file_path = os.path.join(root, file)
                        arcname = os.path.relpath(file_path, start=os.path.dirname(folder))
                        zipf.write(file_path, arcname)
    return output_path

# -------------------------
# Extract a Zip Backup
# -------------------------
def unzip_backup(zip_path: str, extract_to: str):
    """
    Extract backup zip file into a folder.
    """
    with zipfile.ZipFile(zip_path, "r") as zipf:
        zipf.extractall(extract_to)
    return extract_to

# -------------------------
# Test Utility (Run directly)
# -------------------------
if __name__ == "__main__":
    print("=== Utils Test ===")
    os.makedirs("backups", exist_ok=True)

    # Create test backup
    test_backup = "backups/test_backup.zip"
    print(f"📦 Creating backup at {test_backup} ...")
    zip_folders(test_backup)
    print("✅ Backup created.")

    # Extract test backup
    extract_folder = "restored_test"
    print(f"📂 Extracting to {extract_folder} ...")
    unzip_backup(test_backup, extract_folder)
    print("✅ Extracted successfully.")
