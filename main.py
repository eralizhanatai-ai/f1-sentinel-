import threading
from sentinel.processes import monitor_processes
from sentinel.watcher import start_watcher
from sentinel.database import cleanup_old_events, init_db
import uvicorn 
from sentinel.api import app 

init_db()
cleanup_old_events(7)


process_guard = threading.Thread(target=monitor_processes, daemon=True)
process_guard.start()
file_guard = threading.Thread(target=start_watcher, daemon=True)
file_guard.start()

uvicorn.run(app, host="127.0.0.1", port=8000)