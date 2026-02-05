from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Dict, Optional, Any
from datetime import datetime
import uvicorn
import json
import os

app = FastAPI(title="Qwen-OpenClaw Bridge API")

# CORS para permitir llamadas desde cualquier origen (durante desarrollo)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ==================== MODELOS ====================

class TaskRequest(BaseModel):
    """Solicitud de tarea desde Qwen"""
    task_id: str = Field(..., description="ID único de la tarea")
    task_type: str = Field(..., description="Tipo: github_analysis, android_control, web_scrape, etc.")
    prompt: str = Field(..., description="Prompt/instrucción de Qwen")
    context: Optional[Dict[str, Any]] = Field(default={}, description="Contexto adicional")
    requires_human_validation: bool = Field(default=False)

class TaskResponse(BaseModel):
    """Respuesta con resultados para Qwen"""
    task_id: str
    status: str = Field(..., pattern="^(pending|completed|failed|waiting_human)$")
    result: Optional[Any] = None
    error: Optional[str] = None
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    next_action_suggested: Optional[str] = None

class HumanValidation(BaseModel):
    """Validación humana para tareas críticas"""
    task_id: str
    approved: bool
    feedback: Optional[str] = None

class SessionState(BaseModel):
    """Estado persistente de la sesión OpenClaw"""
    session_id: str
    tasks_completed: List[str] = []
    memory: Dict[str, Any] = {}
    last_interaction: datetime = Field(default_factory=datetime.utcnow)

# ==================== BASE DE DATOS EN MEMORIA (persistente en archivo) ====================

DB_FILE = "openclaw_bridge_db.json"

def load_db():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r") as f:
            return json.load(f)
    return {
        "tasks": {},
        "sessions": {},
        "human_validations": {}
    }

def save_db(db):
    with open(DB_FILE, "w") as f:
        json.dump(db, f, indent=2, default=str)

# ==================== ENDPOINTS ====================

@app.post("/api/v1/task", response_model=TaskResponse)
async def create_task(task: TaskRequest):
    """Qwen solicita ejecución de una tarea"""
    db = load_db()
    
    # Guardar tarea
    db["tasks"][task.task_id] = {
        "request": task.dict(),
        "status": "pending",
        "created_at": datetime.utcnow().isoformat()
    }
    save_db(db)
    
    # Aquí tú (humano) ejecutarías la tarea real
    # Por ahora, simulamos respuesta inmediata
    return TaskResponse(
        task_id=task.task_id,
        status="completed",
        result={
            "message": f"Tarea '{task.task_type}' recibida. Ejecútala manualmente y actualiza con /api/v1/task/{{task_id}}/result",
            "instructions": "Usa el endpoint PUT /api/v1/task/{task_id}/result para enviar resultados reales"
        }
    )

@app.put("/api/v1/task/{task_id}/result", response_model=TaskResponse)
async def update_task_result(task_id: str, result: Dict[str, Any]):
    """Tú actualizas el resultado después de ejecutar la tarea"""
    db = load_db()
    
    if task_id not in db["tasks"]:
        raise HTTPException(status_code=404, detail="Task not found")
    
    db["tasks"][task_id]["status"] = result.get("status", "completed")
    db["tasks"][task_id]["result"] = result.get("result")
    db["tasks"][task_id]["error"] = result.get("error")
    db["tasks"][task_id]["updated_at"] = datetime.utcnow().isoformat()
    
    save_db(db)
    
    return TaskResponse(
        task_id=task_id,
        status=db["tasks"][task_id]["status"],
        result=db["tasks"][task_id].get("result"),
        error=db["tasks"][task_id].get("error")
    )

@app.get("/api/v1/task/{task_id}", response_model=TaskResponse)
async def get_task_status(task_id: str):
    """Qwen consulta estado de una tarea"""
    db = load_db()
    
    if task_id not in db["tasks"]:
        raise HTTPException(status_code=404, detail="Task not found")
    
    task = db["tasks"][task_id]
    return TaskResponse(
        task_id=task_id,
        status=task["status"],
        result=task.get("result"),
        error=task.get("error"),
        timestamp=datetime.fromisoformat(task.get("updated_at", task["created_at"]))
    )

@app.post("/api/v1/session", response_model=SessionState)
async def create_session(session: SessionState):
    """Crear/actualizar sesión OpenClaw"""
    db = load_db()
    db["sessions"][session.session_id] = session.dict()
    save_db(db)
    return session

@app.get("/api/v1/session/{session_id}", response_model=SessionState)
async def get_session(session_id: str):
    """Obtener estado de sesión"""
    db = load_db()
    if session_id not in db["sessions"]:
        raise HTTPException(status_code=404, detail="Session not found")
    return SessionState(**db["sessions"][session_id])

@app.post("/api/v1/human-validation", response_model=dict)
async def submit_human_validation(validation: HumanValidation):
    """Registrar validación humana"""
    db = load_db()
    db["human_validations"][validation.task_id] = validation.dict()
    save_db(db)
    return {"message": "Validation recorded", "approved": validation.approved}

@app.get("/api/v1/human-validation/{task_id}")
async def get_human_validation(task_id: str):
    """Qwen consulta si hay validación humana pendiente"""
    db = load_db()
    return db["human_validations"].get(task_id, {"status": "pending"})

@app.get("/api/v1/health")
async def health_check():
    """Endpoint de salud para verificar que la API funciona"""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "message": "Qwen-OpenClaw Bridge API is running",
        "version": "1.0.0"
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)