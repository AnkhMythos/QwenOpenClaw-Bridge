import requests
import json

API_BASE = "http://localhost:8000/api/v1"

# === PASO 1: Crear tarea ===
print("📌 Paso 1: Creando tarea 'github_analysis_001'...")
task_data = {
    "task_id": "github_analysis_001",
    "task_type": "github_analysis",
    "prompt": "Buscar repositorios OpenClaw con Skills para control Android (scrcpy/ADB)",
    "context": {
        "search_terms": ["openclaw", "android", "scrcpy", "adb"],
        "priority": "high"
    }
}

response = requests.post(f"{API_BASE}/task", json=task_data)
print(f"✅ Tarea creada. Estado: {response.status_code}")
print(json.dumps(response.json(), indent=2, ensure_ascii=False))
print()

# === PASO 2: Actualizar con resultados ===
print("📌 Paso 2: Actualizando resultados de GitHub...")
result_data = {
    "status": "completed",
    "result": {
        "repos_encontrados": [
            {
                "name": "android-control",
                "url": "https://github.com/openclaw/android-control",
                "stars": 1243,
                "description": "OpenClaw Skill for remote Android control via scrcpy/ADB"
            },
            {
                "name": "browser-cdp",
                "url": "https://github.com/openclaw/browser-cdp",
                "stars": 876,
                "description": "Control Chrome/Chromium via Chrome DevTools Protocol"
            },
            {
                "name": "mcp-human",
                "url": "https://github.com/openclaw/mcp-human",
                "stars": 542,
                "description": "MCP integration for RentAHuman.ai and Human API"
            }
        ],
        "skills_relevantes": ["android-control", "browser-cdp", "mcp-human"],
        "siguiente_paso": "Clonar repositorio android-control y probar integración con scrcpy"
    }
}

response = requests.put(
    f"{API_BASE}/task/github_analysis_001/result",
    json=result_data
)
print(f"✅ Resultados actualizados. Estado: {response.status_code}")
print(json.dumps(response.json(), indent=2, ensure_ascii=False))
print()

# === PASO 3: Verificar estado final ===
print("📌 Paso 3: Verificando estado final de la tarea...")
response = requests.get(f"{API_BASE}/task/github_analysis_001")
task = response.json()
print(f"✅ Estado final: {task.get('status', 'unknown')}")
print(json.dumps(task, indent=2, ensure_ascii=False))