# F1 Sentinel

Endpoint security monitoring system for F1 engineer workstations.
It detects suspicious activity and shows it on a web dashboard.
Detection only: it does not block or change anything.

## Features

- File Integrity Monitoring (SHA-256 hashes, watchdog): detects created, modified, deleted and moved files
- Process monitoring (psutil): detects newly started processes, flags suspicious ones
- Authentication monitoring (simulated): brute-force detection after 7 failed logins
- Access Control: roles per user, CRITICAL alert on unauthorized access to protected folders
- Detection Engine: severity levels INFO, HIGH, CRITICAL
- SQLite event log with automatic cleanup of old INFO events
- Web dashboard (FastAPI + Chart.js): live status, counters, severity chart, event table

## Run
```
pip install -r requirements.txt
python main.py
```

Then open http://127.0.0.1:8000/dashboard

## Tests
```
python -m pytest
```

## Disclaimer

Educational project. Login events are simulated (simulate_logins.py). The system only detects and logs, it takes no action.


<img width="935" height="866" alt="image" src="https://github.com/user-attachments/assets/28155094-c8f4-41ee-b6d2-aa167c8c938e" />
