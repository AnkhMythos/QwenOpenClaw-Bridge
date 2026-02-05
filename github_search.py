import requests

# Buscar repositorios OpenClaw en GitHub
url = "https://api.github.com/search/repositories"
params = {
    "q": "openclaw android scrcpy",
    "sort": "stars",
    "order": "desc"
}

response = requests.get(url, params=params)
data = response.json()

print("✅ Repositorios encontrados:\n")
for i, repo in enumerate(data['items'][:5], 1):
    print(f"{i}. {repo['name']}")
    print(f"   URL: {repo['html_url']}")
    print(f"   ⭐ Stars: {repo['stargazers_count']}")
    print(f"   📝 Descripción: {repo['description'] or 'Sin descripción'}")
    print()

# Guardar resultados para la API
import json
with open('github_results.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print("💾 Resultados guardados en github_results.json")