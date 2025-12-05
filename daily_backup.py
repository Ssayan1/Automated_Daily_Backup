#!/usr/bin/env python3
import shutil
import os
import datetime
import sys

# --- Configuration ---
SOURCE_DIR = "/etc/nginx"              # **CHANGE THIS:** Files/directory to back up
DEST_DIR_BASE = "/var/backups/daily"   # Backup storage location
BACKUP_FILENAME = f"backup_{datetime.date.today().strftime('%Y%m%d')}.tar.gz"
FULL_DEST_PATH = os.path.join(DEST_DIR_BASE, BACKUP_FILENAME)
# ---------------------

def create_archive(source: str, destination: str) -> bool:
    """Creates a gzipped tar archive of the source directory."""
    try:
        # Base name for the archive (e.g., /var/backups/daily/backup_20251204)
        archive_base = os.path.splitext(os.path.splitext(destination)[0])[0]
        
        shutil.make_archive(
            base_name=archive_base,
            format='gztar',          # Creates a .tar.gz file
            root_dir=os.path.dirname(source), # Start archiving from the parent directory
            base_dir=os.path.basename(source) # Archive the directory itself
        )
        return True
    except Exception as e:
        print(f"Error during backup: {e}", file=sys.stderr)
        return False

def main():
    # 1. Ensure destination directory exists
    os.makedirs(DEST_DIR_BASE, exist_ok=True)
        
    # 2. Perform the backup and check the result
    if create_archive(SOURCE_DIR, FULL_DEST_PATH):
        # 3. Success
        print(f"Backup SUCCESS: Archive created at {FULL_DEST_PATH}")
        sys.exit(0) # Success code
    else:
        # 4. Failure
        print("Backup FAILED.")
        sys.exit(1) # Failure code

if __name__ == "__main__":
    main()
