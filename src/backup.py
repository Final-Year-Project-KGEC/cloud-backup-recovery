import os
import datetime
from utils import zip_folders
from uploader_gdrive import upload_file

if __name__ == "__main__":
    print("=== Cloud Backup Script ===")

    # Ask for Google Drive credentials
    service_account_file = input("Enter path to your service_account.json: ").strip()
    folder_id = input("Enter your Google Drive folder ID: ").strip()

    # Create a backups folder locally
    os.makedirs("backups", exist_ok=True)

    # Create timestamped backup filename
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    backup_name = f"backup_{timestamp}.zip"
    backup_path = os.path.join("backups", backup_name)

    # Zip folders
    print("\n📦 Creating backup zip...")
    zip_folders(backup_path)
    print(f"✅ Backup created at {backup_path}")

    # Upload to Google Drive
    print("☁️ Uploading backup to Google Drive...")
    try:
        file_id = upload_file(backup_path, folder_id, service_account_file)
        print(f"✅ Backup uploaded successfully! File ID: {file_id}")
    except Exception as e:
        print("❌ Failed to upload backup:", e)
