import requests
import uuid

API = "http://localhost:8000"
key = f"api-test-{uuid.uuid4().hex[:6]}"
print('Testing create via /command with name=', key)
try:
    r = requests.post(f"{API}/command",
                      json={"command": f"create {key}"}, timeout=5)
    print('POST /command status:', r.status_code, r.text)
except Exception as e:
    print('POST failed:', e)

try:
    r2 = requests.get(f"{API}/users", timeout=5)
    print('GET /users status:', r2.status_code)
    users = r2.json()
    found = any(u.get('name') == key for u in users)
    print('Found inserted via API?', found)
except Exception as e:
    print('GET failed:', e)
