import requests
import json

resultados = {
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
        "siguiente_paso": "Clonar repositorio android-control"
    }
}

response = requests.put(
    "http://localhost:8000/api/v1/task/github_analysis_001/result",
    json=resultados
)

print("✅ Resultados actualizados en tu API Bridge:")
print(json.dumps(response.json(), indent=2, ensure_ascii=False))