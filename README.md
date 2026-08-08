# PingBot
A lightweight, asynchronous site monitoring microservice built with Python and FastAPI. PingBot allows users to register URLs and continuously monitors their uptime in the background, logging the results to a database.

## Architecture & How It Works
Unlike standard request/response web apps, PingBot utilizes Python's threading module to run a background daemon worker alongside the web server.
- Ingestion: The FastAPI server exposes a REST endpoint to accept new URLs, validating the payload with Pydantic and persisting it to a SQLite database.
- Background Processing: A separate background thread wakes up every 60 seconds, queries the database for registered sites, and pings them using the requests library.
- Resilience: The worker includes a 5-second timeout and robust exception handling to ensure that a downed or unresponsive site doesn't cause the monitoring thread to crash.
- Persistence: The status code (UP/DOWN) and timestamp of every ping are logged to a secondary database table, creating an audit trail.

## Tech Stack
- Framework: FastAPI
- ASGI Server: Uvicorn
- Database: SQLite3 (via Python's built-in sqlite3 module)
- Concurrency: Python threading (Background Daemon)
- HTTP Client: `requests`

## API Endpoints
PingBot automatically generates interactive Swagger UI documentation.

| Method |	Endpoint |	Description |
|:---: | :---: | :---: |
| GET |	`/health` |	Returns a JSON object confirming the API is running. |
| POST |	`/add-site` |	Accepts a JSON `body {"url": "https://example.com"}` to add a site to the monitor. |
| GET |	`/status` |	Retrieves the 20 most recent ping logs, including URL, status (UP/DOWN), and timestamp. |

## Local Setup
1. Clone the repository:
 ```
git clone https://github.com/Phoenix1504e/pingbot.git pingbotcd pingbot
 ```

3. Create and activate a virtual environment:
- Windows:
```bash
python -m venv env
./env\Scripts\activate
```
- Linux/Mac
```
python3 -m venv env
source env/bin/activate
```
3. Install dependencies:
```
pip install -r requirements.txt
```
4. Run the server:
```
uvicorn main:app --reload
```
5. Interact with the API:
- View the interactive API docs: `http://127.0.0.1:8000/docs`
- Check the server health: `http://127.0.0.1:8000/health`
- View ping logs: `http://127.0.0.1:8000/status`
