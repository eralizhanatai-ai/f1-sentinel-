import psutil
from datetime import datetime 
from sentinel.models import SecurityEvent, Severity 
from sentinel.database import insert_event 
import time 
import getpass 

SUSPICIOUS_PROCESSES = {"cmd.exe", "powershell.exe", "regedit.exe"}
CRITICAL_PROCESSES = {"mimikatz.exe", "nc.exe"}
IGNORED_PROCESSES = {"dllhost.exe", "promoutil.exe", 
                     "webviewhost64.exe", "ixnloginserver.exe", "conhost.exe"}

def get_severity(name):
    if name.lower() in CRITICAL_PROCESSES:
        return Severity.CRITICAL
    if name.lower() in SUSPICIOUS_PROCESSES:
        return Severity.HIGH
    return Severity.INFO

def get_process_names():
    names = set()
    for proc in psutil.process_iter(["pid", "name"]):
        names.add(proc.info["name"])
    return names


def report_process(name):
    event = SecurityEvent(
        user = getpass.getuser(),
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        source = "process",
        message = f"Process started: {name}",
        severity = get_severity(name)
    )
    insert_event(event)

def monitor_processes():
    before = get_process_names()
    while True:
        time.sleep(5)
        after = get_process_names()
        for name in after-before:
            if not name:
                continue
            if name.lower() in IGNORED_PROCESSES:
                continue
            report_process(name)
        before = after

if __name__ == "__main__":
    monitor_processes()
