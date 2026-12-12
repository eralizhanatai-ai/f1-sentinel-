from datetime import datetime 
from sentinel.models import SecurityEvent, Severity 
from sentinel.database import insert_event 

MAX_FAILED_LOGINS = 7
failed_logins = {}

def report_login(user, success):
    if success:
        failed_logins[user] = 0
        message = f"Login success: {user}"
    else:
        failed_logins[user] = failed_logins.get(user, 0) + 1
        message = f"Login failed: {user}"
        if failed_logins[user] == MAX_FAILED_LOGINS:
            alert = SecurityEvent(
                user = user,
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                source = "auth",
                message = f"Brute force suspected: {user}",
                severity = Severity.HIGH
            )
            insert_event(alert)
            lock = SecurityEvent(
                        user = user, 
                        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        source = "auth",
                        message = f"Account locked for 30 min: {user}",
                        severity = Severity.HIGH
                        )
            insert_event(lock)
    event = SecurityEvent(
        user = user,
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        source = "auth",
        message = message,
        severity = Severity.INFO
    )
    insert_event(event) 
