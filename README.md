# voice-crud-app

A small full-stack demo that provides voice-driven CRUD operations (create / read / update / delete) over a simple Users collection. The project pairs a Python FastAPI backend with a React frontend. The backend exposes a small API and a lightweight natural-language interpreter to convert spoken commands into CRUD actions; the frontend provides a simple UI for issuing commands and listing records.

## Key features
- FastAPI backend (`backend/`) exposing:
  - `GET /users` — returns a list of users
  - `POST /command` — accepts a natural-language command (string) and executes a CRUD action
- React frontend (`frontend/`) with components to record or type commands and show user records
- Small persistent store (Mongo collection accessed from `backend/database.py`)

## Project structure

- `backend/` — Python API and agent logic
  - `main.py` — FastAPI app (exported as `app`)
  - `database.py` — DB connection / collection
  - `langchain_agent.py` — command interpreter (parses voice/text into intent)
  - `models.py` — Pydantic models (if used)
  - `requirements.txt`
  - `venv/` — (optional, local virtual environment)
- `frontend/` — React app
  - `src/` — React source
  - `src/services/api.js` — API helper (talks to backend at `http://localhost:8000` by default)
  - `package.json`

## Run (development)

Backend (Windows PowerShell):

```powershell
cd backend
# activate venv (if present)
. .\venv\Scripts\Activate.ps1

# install dependencies (only once)
python -m pip install -r requirements.txt

# start server
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

Frontend (separate terminal):

```powershell
cd frontend
npm install
npm run dev
```

Notes:
- The frontend `src/services/api.js` points at `http://localhost:8000` by default. Ensure the backend is running on that host/port or change `API_URL`.
- If PowerShell blocks activation scripts, run the activation with a temporary bypass:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass -Force; . .\venv\Scripts\Activate.ps1
```

## Endpoints

- GET /users — returns JSON array of users (no `_id` in response)
- POST /command — accepts `{ command: "<natural language>" }` and returns result JSON like `{ message: "Added Alice" }` or `{ users: [...] }`

## Testing & debugging tips
- To reproduce frontend timeouts, try calling the backend directly:

```powershell
curl http://127.0.0.1:8000/users
```

- If `uvicorn` raises `ModuleNotFoundError: No module named 'app'` start it with `main:app` (the app variable is in `backend/main.py`).

## Contribution / Next steps
- Add environment configuration (e.g., `.env`) for DB connection strings.
- Add tests for the interpreter in `backend/`.
- Harden error handling for the agent and add more edge-case command tests.

## License
MIT-style (add your own LICENSE file if sharing externally)
