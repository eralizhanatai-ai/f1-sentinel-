from sentinel.database import init_db 
from sentinel.auth import report_login

init_db()
for i in range(7):
    report_login("Charles", False)
report_login("Charles", True)