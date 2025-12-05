#!/bin/bash

# --- Configuration ---
LOG_FILE="/var/log/daily_backup.log" 
PYTHON_SCRIPT="/opt/automation/backup_project/daily_backup.py" 
RECIPIENT_EMAIL="your.sre.email@company.com" # **CHANGE THIS**
# ---------------------

# 1. Execute the Python script and redirect all output (stdout & stderr) to the log file
$PYTHON_SCRIPT &>> $LOG_FILE

# 2. Capture the exit code of the Python script ($?)
EXIT_CODE=$?

# 3. Determine success/failure and set the email subject
if [ $EXIT_CODE -eq 0 ]; then
    SUBJECT="SUCCESS: Linux Daily Backup Completed"
    STATUS_MESSAGE="Backup completed successfully. Log details follow."
else
    SUBJECT="FAILURE: Linux Daily Backup Failed (Code $EXIT_CODE)"
    STATUS_MESSAGE="Backup failed. Check $LOG_FILE for full details."
fi

# 4. Construct and send the email
# The body includes the status message and the last 20 lines of the log.
(echo "$STATUS_MESSAGE"; echo ""; echo "--- Last 20 Lines of Log ---"; tail -n 20 $LOG_FILE) | mail -s "$SUBJECT" $RECIPIENT_EMAIL

# 5. Exit with the original code
exit $EXIT_CODE
