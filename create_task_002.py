# save as create_task_002.py
import requests
requests.post("http://localhost:8000/api/v1/task", json={
    "task_id": "agent_frameworks_real_002",
    "task_type": "research",
    "prompt": "Analizar frameworks reales de agentes autónomos febrero 2026",
    "context": {"focus": "capacidades reales vs. hype"}
})
print("✅ Tarea creada")
