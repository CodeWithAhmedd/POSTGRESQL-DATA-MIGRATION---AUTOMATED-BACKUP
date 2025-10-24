import os
import datetime
import subprocess
from pydrive2.auth import GoogleAuth
from pydrive2.drive import GoogleDrive

# === CONFIGURATION ===
POSTGRES_PATH = r"C:\Program Files\PostgreSQL\18\bin\pg_dump.exe"
DB_NAME = "EliteVehicles"
DB_USER = "postgres"
TABLE_NAME = "evdata"
BACKUP_DIR = r"D:\DATA MIGRATION"
CREDENTIALS_PATH = os.path.join(BACKUP_DIR, "credentials.json")

# === STEP 1: Create PostgreSQL backup ===
today = datetime.date.today().strftime("%Y_%m_%d")
backup_file = os.path.join(BACKUP_DIR, f"{TABLE_NAME}_backup_{today}.dump")

print("🔹 Creating backup...")

try:
    subprocess.run(
        [
            POSTGRES_PATH,
            "-U", DB_USER,
            "-d", DB_NAME,
            "-t", TABLE_NAME,
            "-F", "c",
            "-f", backup_file
        ],
        check=True
    )
    print(f"✅ Backup created successfully: {backup_file}")
except subprocess.CalledProcessError:
    print("❌ Backup failed. Check PostgreSQL path, user, or password.")
    exit()

# === STEP 2: Authenticate Google Drive ===
print("🔹 Connecting to Google Drive...")
gauth = GoogleAuth()
gauth.LoadCredentialsFile(CREDENTIALS_PATH)

if not gauth.credentials:
    gauth.LocalWebserverAuth()
    gauth.SaveCredentialsFile(CREDENTIALS_PATH)
else:
    gauth.LoadCredentialsFile(CREDENTIALS_PATH)

drive = GoogleDrive(gauth)

# === STEP 3: Upload file to Google Drive ===
print("🔹 Uploading to Google Drive...")
file_drive = drive.CreateFile({'title': os.path.basename(backup_file)})
file_drive.SetContentFile(backup_file)
file_drive.Upload()

print("☁️ File uploaded to Google Drive successfully!")
