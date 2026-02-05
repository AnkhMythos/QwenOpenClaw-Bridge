from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, Any
from datetime import datetime
import json
import os

app = FastAPI(title="Qwen-OpenClaw Bridge")

# CORS para desarrollo
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DB_FILE = "openclaw_bridge_db.json"

def load_db():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"tasks": {}, "sessions": {}}

def save_db(db):
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(db, f, indent=2, default=str)

class TaskRequest(BaseModel):
    task_id: str
    task_type: str
    prompt: str
    context: Dict[str, Any] = {}

@app.post("/api/v1/task")
async def create_task(task: TaskRequest):
    db = load_db()
    db["tasks"][task.task_id] = {
        "request": task.dict(),
        "status": "pending",
        "created_at": datetime.utcnow().isoformat()
    }
    save_db(db)
    return {
        "task_id": task.task_id,
        "status": "pending",
        "message": "✅ Tarea recibida. Ejecútala manualmente y actualiza con PUT /api/v1/task/{task_id}/result"
    }

@app.put("/api/v1/task/{task_id}/result")
async def update_task_result(task_id: str, result: Dict[str, Any]):
    db = load_db()
    if task_id not in db["tasks"]:
        return {"error": "Task not found"}
    
    db["tasks"][task_id]["status"] = result.get("status", "completed")
    db["tasks"][task_id]["result"] = result.get("result")
    db["tasks"][task_id]["updated_at"] = datetime.utcnow().isoformat()
    save_db(db)
    
    return {
        "task_id": task_id,
        "status": db["tasks"][task_id]["status"],
        "result": db["tasks"][task_id].get("result")
    }

@app.get("/api/v1/task/{task_id}")
async def get_task(task_id: str):
    db = load_db()
    task = db["tasks"].get(task_id)
    if not task:
        return {"error": "Task not found"}
    return task

@app.get("/api/v1/health")
async def health():
    return {
        "status": "healthy",
        "active_tasks": len(load_db()["tasks"]),
        "timestamp": datetime.utcnow().isoformat()
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)