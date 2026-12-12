import hashlib 
from datetime import datetime 
from sentinel.models import SecurityEvent, Severity 
from sentinel.database import insert_event 
import getpass 
from sentinel.access import is_allowed

def calculate_hash(path):
    sha = hashlib.sha256()
    with open(path, "rb") as f:
        data = f.read()
        sha.update(data)
        return sha.hexdigest()


def check_file(path, known_hash):
    current_hash = calculate_hash(path)
    if current_hash == known_hash:
        return False 
    else:
        report_change(path, "modified")
        return True 

def get_file_severity(path):
    if path.lower().endswith((".exe", ".bat", ".ps1")):
        return Severity.HIGH
    return Severity.INFO


def report_change(path, action):
    user = getpass.getuser()
    event = SecurityEvent(
        user = user,
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        source = "fim",
        message = f"File {action}: {path}",
        severity = get_file_severity(path)
    )
    insert_event(event)

    if not is_allowed(user, path):
        alert = SecurityEvent(
            user = user, 
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            source = "fim",
            message = f"Unauthorized access: {path}",
            severity = Severity.CRITICAL
        )
        insert_event(alert)

if __name__ == "__main__":
    baseline = calculate_hash("test.txt")
    print(check_file("test.txt", baseline))
