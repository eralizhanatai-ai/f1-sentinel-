from fastapi import FastAPI 
from sentinel.database import get_events
from fastapi.responses import FileResponse

app = FastAPI()

@app.get("/")
def home():
    return {"status": "Sentinel is running"}

@app.get("/events")
def events():
    rows = get_events()
    result = []
    for row in rows:
        result.append({"user":row[0], "timestamp":row[1],"source":row[2], 
                       "severity":row[3], "message":row[4] })
    return result 

@app.get("/dashboard")
def dashboard():
    return FileResponse("sentinel/static/index.html")
