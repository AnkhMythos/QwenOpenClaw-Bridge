# 🦞 Qwen-OpenClaw Bridge API

API REST que permite a Qwen (LLM) colaborar contigo en modo "OpenClaw" mediante llamadas HTTP simuladas.

## 🚀 Despliegue rápido (gratis)

### Opción 1: Render.com (recomendado)
1. Crea cuenta en https://render.com
2. Nuevo "Web Service"
3. Conecta tu repo de GitHub
4. Configura:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `python main.py`
   - Plan: Free
5. Deploy → Obtendrás URL tipo: `https://qwen-openclaw.onrender.com`

### Opción 2: Railway.app
1. https://railway.app → New Project → Deploy from GitHub
2. Variables de entorno: ninguna necesaria
3. Deploy → URL automática

### Opción 3: Local (pruebas)
```bash
pip install -r requirements.txt
python main.py
# Accede a http://localhost:8000/docs