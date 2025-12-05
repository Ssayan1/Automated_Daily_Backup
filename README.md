# 🐍 Linux Daily Backup Automation (Python, Bash, Cron)

## 🎯 Project Goal: Eliminating Toil (SRE Practice)

This project demonstrates the core SRE practice of **eliminating manual toil** by automating a critical system administration task: daily server backups. It utilizes a combination of **Python** for complex logic (archiving, error handling), **Bash** for robust execution control and logging, and **Cron** for scheduling.

The pipeline ensures critical files are safely archived every day and provides immediate, context-rich notifications on both success and failure.

---

## 🛠️ Technology Stack

* **Primary Scripting Language:** Python 3 (standard library only)
* **Execution & Control:** Bash Shell Scripting
* **Scheduling:** Cron Daemon
* **Operating System:** Linux (tested on Debian/Ubuntu derivatives)
* **Dependencies:** `shutil` (Python), `mailutils` or `mailx` (Linux utility for email)

---

## 🚀 The Automation Pipeline

The project relies on a 3-part execution flow:

1.  **`daily_backup.py` (The Worker):** Performs the backup using the `shutil` library, compresses the directory into a timestamped `.tar.gz` file, and exits with a standardized code (`0` for success, non-zero for failure).
2.  **`run_backup.sh` (The Controller):** Executes the Python script, captures all output into a log file, checks the Python script's exit code (`$?`), and constructs an email notification detailing the result.
3.  **Cron (The Scheduler):** Calls `run_backup.sh` daily at 2:00 AM, ensuring continuous, automated execution.

### Key SRE Concepts Demonstrated

* ✅ **Toil Reduction:** Fully automates the daily backup process.
* ✅ **Robust Monitoring:** Immediate, proactive notifications for both success and failure states.
* ✅ **Error Handling:** Uses standardized exit codes to ensure the Controller script always knows the Worker's status.
* ✅ **Logging:** All execution details are captured in a dedicated log file (`/var/log/daily_backup.log`).

---

## ⚙️ Configuration & Setup

### 1. File Structure

Place the scripts in a suitable location on your target Linux server:

```bash 
/opt/automation/backup_project/ 
├── daily_backup.py 
└── run_backup.sh
```

### 2. Configuration (Mandatory Edits)

**A. Configure `daily_backup.py`**

Modify the `SOURCE_DIR` variable to point to the actual directory or files you intend to back up.

```python
# --- Configuration ---
SOURCE_DIR = "/etc/nginx"              # <-- CHANGE THIS! e.g., /var/log/apache2
DEST_DIR_BASE = "/var/backups/daily"   # Backup storage location
#
```

**B. Configure `run_backup.py`**

Modify the RECIPIENT_EMAIL to your monitoring or personal email address.

```bash
# --- Configuration ---
LOG_FILE="/var/log/daily_backup.log" 
RECIPIENT_EMAIL="your.sre.email@company.com" # <-- CHANGE THIS!
# ...
```

### 3. Permissions & Dependencies

Ensure both scripts are executable and the mail utility is installed.

```bash
# Set executable permissions
chmod +x /opt/automation/backup_project/*.sh
chmod +x /opt/automation/backup_project/*.py

# Install mail utility (example for Debian/Ubuntu)
sudo apt update && sudo apt install mailutils
```

---

## 🗓️ Scheduling the Automation

🗓️Set the Cron job to execute the wrapper script daily. The following command schedules the script to run at 2:00 AM (0 2) every day.

1. Open your crontab:

```bash
crontab -e
```
2. Add the following line:

```bash
0 2 * * * /opt/automation/backup_project/run_backup.sh
``

---

## 📧 Example Notification Output

Success Email:
```
Field	Value
Subject	SUCCESS: Linux Daily Backup Completed
Body (Partial)	Backup completed successfully. Log details follow.

```
Failure Email:
```
Field	Value
Subject	FAILURE: Linux Daily Backup Failed (Code 1)
Body (Partial)	Backup failed. Check /var/log/daily_backup.log for full details.
```
