# websocket_bridge.py
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from typing import Dict, List
import json
import asyncio
from datetime import datetime

app = FastAPI(title="Qwen-OpenClaw WebSocket Bridge")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Gestor de conexiones activas
class ConnectionManager:
    def __init__(self):
        self.active_connections: Dict[str, WebSocket] = {}  # session_id → websocket
    
    async def connect(self, websocket: WebSocket, session_id: str):
        await websocket.accept()
        self.active_connections[session_id] = websocket
        await self.broadcast_system(f"✅ Sesión {session_id} conectada")
    
    def disconnect(self, session_id: str):
        self.active_connections.pop(session_id, None)
    
    async def send_personal_message(self, message: dict, session_id: str):
        ws = self.active_connections.get(session_id)
        if ws:
            await ws.send_text(json.dumps(message))
    
    async def broadcast(self, message: dict):
        for ws in self.active_connections.values():
            await ws.send_text(json.dumps(message))
    
    async def broadcast_system(self, text: str):
        await self.broadcast({
            "event": "system_message",
            "data": {"text": text, "timestamp": datetime.utcnow().isoformat()}
        })

manager = ConnectionManager()

@app.websocket("/ws/{session_id}")
async def websocket_endpoint(websocket: WebSocket, session_id: str):
    await manager.connect(websocket, session_id)
    try:
        # Escuchar mensajes del cliente (humano)
        while True:
            data = await websocket.receive_text()
            try:
                msg = json.loads(data)
                await handle_client_message(msg, session_id)
            except json.JSONDecodeError:
                await manager.send_personal_message(
                    {"event": "error", "data": {"message": "JSON inválido"}}, 
                    session_id
                )
    except WebSocketDisconnect:
        manager.disconnect(session_id)
        await manager.broadcast_system(f"⚠️ Sesión {session_id} desconectada")

async def handle_client_message(msg: dict, session_id: str):
    action = msg.get("action")
    
    if action == "execute_task":
        # Aquí tú (humano) ejecutarías la tarea real
        # Por ahora simulamos progreso
        await manager.send_personal_message({
            "event": "task_started",
            "data": {"task_id": msg.get("task_id"), "action": action}
        }, session_id)
        
        # Simular progreso en tiempo real
        for i in range(1, 4):
            await asyncio.sleep(1)
            await manager.send_personal_message({
                "event": "task_progress",
                "data": {
                    "task_id": msg.get("task_id"),
                    "progress": i * 33,
                    "message": f"Paso {i}/3 completado"
                }
            }, session_id)
        
        await manager.send_personal_message({
            "event": "task_completed",
            "data": {
                "task_id": msg.get("task_id"),
                "result": "✅ Tarea simulada completada"
            }
        }, session_id)
    
    elif action == "ping":
        await manager.send_personal_message({
            "event": "pong",
            "data": {"timestamp": datetime.utcnow().isoformat()}
        }, session_id)

@app.get("/api/v1/health")
async def health():
    return {
        "status": "healthy",
        "active_sessions": list(manager.active_connections.keys()),
        "timestamp": datetime.utcnow().isoformat()
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)