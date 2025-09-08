import os
from uploader_gdrive import list_files, download_file
from utils import unzip_backup

if __name__ == "__main__":
    print("=== Cloud Backup Restore ===")

    # Get user inputs
    service_account_file = input("Enter path to your service_account.json: ").strip()
    folder_id = input("Enter your Google Drive folder ID: ").strip()
    extract_to = input("Enter folder to restore backup to (e.g., ./restored): ").strip()

    os.makedirs(extract_to, exist_ok=True)

    # List available backups
    print("\n📂 Checking backups in Drive...")
    files = list_files(folder_id, service_account_file)

    if not files:
        print("❌ No backups found in the folder.")
        exit()

    # Show backups to user
    print("\nAvailable backups:")
    for i, f in enumerate(files, start=1):
        print(f"{i}. {f['name']} (created: {f['createdTime']}, id: {f['id']})")

    # Ask user which backup to restore
    choice = input(f"Enter the number of the backup to restore (1-{len(files)}): ").strip()
    try:
        choice_idx = int(choice) - 1
        backup_file = files[choice_idx]
    except (ValueError, IndexError):
        print("❌ Invalid choice.")
        exit()

    # Download selected backup
    backup_zip_path = os.path.join(extract_to, backup_file["name"])
    print(f"\n⬇️ Downloading backup: {backup_file['name']} ...")
    download_file(backup_file["id"], backup_zip_path, service_account_file)
    print(f"✅ Backup downloaded to {backup_zip_path}")

    # Extract backup
    print(f"📂 Extracting backup to {extract_to} ...")
    unzip_backup(backup_zip_path, extract_to)
    print("✅ Restore completed successfully!")
