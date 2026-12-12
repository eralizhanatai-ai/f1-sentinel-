from watchdog.events import FileSystemEventHandler 
import time 
from watchdog.observers import Observer 
from sentinel.fim import report_change 





class Changing(FileSystemEventHandler):
    def on_modified(self, event):
        if event.is_directory:
            return 
        if ".db" in event.src_path:
            return 
        report_change(event.src_path, "modified")


    def on_deleted(self, event):
        if event.is_directory:
            return 
        if ".db" in event.src_path:
            return 
        report_change(event.src_path, "deleted")


    def on_created(self, event):
        if event.is_directory:
            return 
        if ".db" in event.src_path:
            return 
        report_change(event.src_path, "created")


    def on_moved(self, event):
        if event.is_directory:
            return 
        if ".db" in event.src_path:
            return 
        report_change(f"{event.src_path} -> {event.dest_path}", "moved")



def start_watcher():
    handler = Changing()
    observer = Observer()
    observer.schedule(handler, ".", recursive=False)
    observer.start()
    while True:
        time.sleep(1)

if __name__ == "__main__":
    start_watcher()
