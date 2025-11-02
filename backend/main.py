from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from database import collection
from models import User
from langchain_agent import interpret_command


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/users")
def get_users():
    users = list(collection.find({}, {"_id": 0}))
    return users


@app.post("/command")
def execute_command(data: dict):
    command = data.get("command", "")
    try:
        parsed = interpret_command(command)
    except Exception as e:
        # Return error details to help debugging the 500
        import traceback
        tb = traceback.format_exc()
        return JSONResponse(status_code=500, content={"error": str(e), "trace": tb})
    intent = parsed.get("intent")
    name = parsed.get("name")

    if intent == "create":
        collection.insert_one({"name": name})
        return {"message": f"Added {name}"}
    elif intent == "read":
        users = list(collection.find({}, {"_id": 0}))
        return {"users": users}
    elif intent == "update":
        old = parsed.get("old_name")
        new = parsed.get("new_name")
        collection.update_one({"name": old}, {"$set": {"name": new}})
        return {"message": f"Updated {old} to {new}"}
    elif intent == "delete":
        collection.delete_one({"name": name})
        return {"message": f"Deleted {name}"}
    else:
        return {"message": "Could not interpret command"}
