import io
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload, MediaIoBaseDownload
from google.oauth2 import service_account

# -------------------------
# Authenticate with Service Account
# -------------------------
def authenticate(service_account_file: str):
    """
    Authenticate to Google Drive API using a service account JSON key.
    """
    SCOPES = ["https://www.googleapis.com/auth/drive"]
    creds = service_account.Credentials.from_service_account_file(
        service_account_file, scopes=SCOPES
    )
    service = build("drive", "v3", credentials=creds)
    return service

# -------------------------
# Upload File
# -------------------------
def upload_file(file_path: str, folder_id: str, service_account_file: str):
    """
    Upload a file to Google Drive inside a specific folder.
    Returns the uploaded file ID.
    """
    service = authenticate(service_account_file)

    file_metadata = {"name": file_path.split("/")[-1], "parents": [folder_id]}
    media = MediaFileUpload(file_path, resumable=True)

    file = service.files().create(
        body=file_metadata, media_body=media, fields="id"
    ).execute()

    return file.get("id")

# -------------------------
# List Files in Folder
# -------------------------
def list_files(folder_id: str, service_account_file: str, max_files: int = 10):
    """
    List recent files from a Google Drive folder.
    """
    service = authenticate(service_account_file)

    query = f"'{folder_id}' in parents"
    results = service.files().list(
        q=query,
        orderBy="createdTime desc",
        pageSize=max_files,
        fields="files(id, name, createdTime)"
    ).execute()

    files = results.get("files", [])
    return files

# -------------------------
# Download File
# -------------------------
def download_file(file_id: str, destination: str, service_account_file: str):
    """
    Download a file from Google Drive by file ID.
    """
    service = authenticate(service_account_file)

    request = service.files().get_media(fileId=file_id)
    fh = io.FileIO(destination, "wb")
    downloader = MediaIoBaseDownload(fh, request)

    done = False
    while not done:
        status, done = downloader.next_chunk()
        if status:
            print(f"⬇️ Download progress: {int(status.progress() * 100)}%")

    return destination

# -------------------------
# Run as Script (Interactive Mode)
# -------------------------
if __name__ == "__main__":
    print("=== Google Drive Backup Uploader ===")
    service_account_file = input("Enter path to your service_account.json: ").strip()
    folder_id = input("Enter your Google Drive folder ID: ").strip()

    print("\nChoose an option:")
    print("1. Upload a file")
    print("2. List files in folder")
    print("3. Download a file")
    choice = input("Enter choice (1/2/3): ").strip()

    if choice == "1":
        file_path = input("Enter path to file you want to upload: ").strip()
        file_id = upload_file(file_path, folder_id, service_account_file)
        print(f"✅ Uploaded successfully! File ID: {file_id}")

    elif choice == "2":
        files = list_files(folder_id, service_account_file)
        if not files:
            print("No files found in the folder.")
        else:
            print("\n📂 Files in Drive folder:")
            for f in files:
                print(f" - {f['name']} (id: {f['id']}, created: {f['createdTime']})")

    elif choice == "3":
        file_id = input("Enter file ID to download: ").strip()
        destination = input("Enter destination path (e.g. ./restored.zip): ").strip()
        download_file(file_id, destination, service_account_file)
        print(f"✅ File downloaded to {destination}")

    else:
        print("❌ Invalid choice.")
