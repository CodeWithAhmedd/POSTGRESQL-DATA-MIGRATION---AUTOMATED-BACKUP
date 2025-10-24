import os
import datetime
import subprocess

# === Settings ===
rclone_path = r"D:\rclone\rclone.exe"  # path to rclone.exe
local_file = r"D:\DATA MIGRATION\evdata_backup.dump"  # file location
remote_folder = "gdrive:Backups"  # Google Drive folder name
log_file = r"D:\rclone\upload_log.txt"  # log file

# === Timestamp (optional, adds date to filename) ===
timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
backup_name = f"evdata_backup_{timestamp}.dump"
temp_copy = os.path.join("D:\\DATA MIGRATION", backup_name)

# === Create copy with timestamp ===
os.system(f'copy "{local_file}" "{temp_copy}"')

# === Run Rclone Upload ===
command = [
    rclone_path,
    "copy",
    temp_copy,
    remote_folder,
    "--progress",
    "--log-file", log_file
]

subprocess.run(command)

# === Cleanup local copy (optional) ===
os.remove(temp_copy)

print("✅ Backup uploaded successfully to Google Drive!")
