from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import sqlite3
import threading  # <-- ADD THIS
from database import init_db, get_db_connection 
from monitor import monitor_sites # <-- ADD THIS

app = FastAPI()

@app.on_event("startup")
def startup_event():
    init_db()
    # <-- ADD THESE TWO LINES BELOW:
    thread = threading.Thread(target=monitor_sites, daemon=True)
    thread.start()

class SiteInput(BaseModel):
    url: str

@app.get("/health")
def check_health():
    return {"status": "running", "version": "1.0"}

@app.post("/add-site")
def add_site(site: SiteInput):
    try:
        conn = get_db_connection() 
        cursor = conn.cursor()
        
        cursor.execute("INSERT INTO sites (url) VALUES (?)", (site.url,))
        conn.commit()
        conn.close()
        
        return {"message": f"Successfully added {site.url} to the monitor."}
    
    except sqlite3.IntegrityError:
        raise HTTPException(status_code=400, detail="This URL is already being monitored.")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/status")
def get_status():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Grab the 20 most recent pings and join them with the sites table to get the URL
    cursor.execute('''
        SELECT sites.url, pings.status, pings.timestamp 
        FROM pings 
        JOIN sites ON pings.site_id = sites.id 
        ORDER BY pings.timestamp DESC 
        LIMIT 20
    ''')
    
    logs = cursor.fetchall()
    conn.close()
    
    # Format it nicely into a list of dictionaries for the JSON response
    results = []
    for log in logs:
        results.append({
            "url": log[0],
            "status": log[1],
            "time": log[2]
        })
        
    return {"logs": results}