import time
import requests
from database import get_db_connection

def monitor_sites():
    print("--- Background monitor has started! ---")
    
    while True:
        # 1. Open connection RIGHT BEFORE we need it
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, url FROM sites")
        sites = cursor.fetchall() 

        if not sites:
            pass 
        else:
            for site in sites:
                site_id = site[0]
                url = site[1]
                
                try:
                    response = requests.get(url, timeout=5)
                    
                    if response.status_code == 200:
                        status = "UP"
                        print(f"[UP] {url}")
                    else:
                        status = "DOWN"
                        print(f"[DOWN] {url} (Status: {response.status_code})")
                        
                except requests.exceptions.RequestException:
                    status = "DOWN"
                    print(f"[DOWN] {url} (Connection Failed)")
                
                cursor.execute("INSERT INTO pings (site_id, status) VALUES (?, ?)", (site_id, status))
                conn.commit()
        
        # 2. Close connection IMMEDIATELY after we are done writing
        conn.close() 
        
        # 3. NOW sleep for 60 seconds
        time.sleep(60)