"""
Genera informe técnico en Markdown desde los datos de tu API local
Versión robusta: maneja campos opcionales y estructuras variables
"""

import requests
import json
from datetime import datetime, timezone

API_URL = "http://localhost:8000/api/v1/task/agent_frameworks_real_002"

try:
    # Leer datos de tu API local
    response = requests.get(API_URL, timeout=5)
    task_data = response.json()
    
    if task_data.get("status") != "completed":
        print("❌ La tarea aún no está completada. Ejecuta update_task_002.py primero.")
        print(f"   Estado actual: {task_data.get('status', 'desconocido')}")
        exit(1)
    
    result = task_data.get("result", {})
    frameworks = result.get("frameworks_verificados", [])
    
    if not frameworks:
        print("❌ No se encontraron frameworks en los datos de la API.")
        print("   Estructura recibida:")
        print(json.dumps(result, indent=2, ensure_ascii=False))
        exit(1)
    
    # Generar informe en Markdown - versión robusta
    report = f"""# 📊 Informe Técnico: Frameworks de Agentes Autónomos (Febrero 2026)

*Generado el {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S')} UTC desde Qwen-OpenClaw Bridge*

## 🔎 Resumen Ejecutivo

En febrero 2026, el ecosistema de agentes autónomos ofrece frameworks maduros para **colaboración multi-agente** y **integración con herramientas**, pero **ninguno proporciona "manos" (control físico) out-of-the-box**. El control de dispositivos requiere integración manual con herramientas existentes (scrcpy, ADB, APIs IoT).

## 📈 Comparativa de Frameworks

| Framework | Stars GitHub | Madurez | Casos de Uso | Limitaciones Clave |
|-----------|--------------|---------|--------------|-------------------|
"""
    
    for fw in frameworks:
        nombre = fw.get("nombre", "N/A")
        stars = fw.get("stars_github", "N/A")
        uso = fw.get("casos_uso_reales", "N/A")
        # Tomar primera limitación si existe
        limitaciones = fw.get("limitaciones_reales", [])
        limit = limitaciones[0] if limitaciones else "N/A"
        
        # Estado visual basado en nombre
        if any(x in nombre for x in ["AutoGen", "LangGraph", "CrewAI"]):
            estado = "✅ Consolidado"
        else:
            estado = "⚠️ Experimental"
        
        report += f"| **{nombre}** | {stars} | {estado} | {uso} | {limit} |\n"
    
    report += f"""

## 💡 Recomendación Práctica

> **Para prototipos educativos**: usar **LangGraph + scripts Python personalizados**.  
> **Evitar depender** de proyectos hipotéticos no verificables (ej.: Skills "oficiales" de OpenClaw).

## 🔗 Fuentes Verificables

"""
    
    fuentes = result.get("fuentes_verificables", [])
    if fuentes:
        for fuente in fuentes:
            report += f"- {fuente}\n"
    else:
        report += "- Sin fuentes registradas\n"
    
    report += f"""

## ⚠️ Nota sobre OpenClaw / ClawdBots

OpenClaw es un **experimento técnico comunitario interesante**, pero:
- ❌ NO es un framework consolidado como AutoGen/LangGraph
- ❌ Repositorios fragmentados sin mantenimiento centralizado
- ❌ Skills como "android-control" son POCs (proof-of-concept), no productos estables
- ⚠️ **No recomendado para producción** en febrero 2026

## 📁 Metadatos del Informe

- **ID de tarea**: `agent_frameworks_real_002`
- **Timestamp análisis**: {result.get('timestamp_analisis', 'N/A')}
- **Frameworks analizados**: {len(frameworks)}
- **Almacenado en**: `openclaw_bridge_db.json` (persistente en tu disco)
- **Generado por**: Qwen-OpenClaw Bridge (flujo humano-IA colaborativo)
"""

    # Guardar informe
    filename = f"informe_agentes_{datetime.now(timezone.utc).strftime('%Y%m%d_%H%M%S')}.md"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(report)
    
    print(f"✅ Informe técnico generado exitosamente:")
    print(f"   📄 {filename}")
    print(f"\n📌 Contenido resumido:")
    print(f"   - {len(frameworks)} frameworks analizados")
    print(f"   - Comparativa técnica con tabla Markdown")
    print(f"   - Recomendaciones prácticas realistas")
    print(f"\n💡 Abre el archivo en VS Code:")
    print(f"   - Click derecho → 'Open Preview' para ver con formato")
    print(f"   - O presiona `Ctrl+Shift+V` en el editor")

except requests.exceptions.ConnectionError:
    print("❌ Error: No se pudo conectar a tu API local")
    print("   ¿El servidor está corriendo? Ejecuta 'python main.py' en otra terminal")
except Exception as e:
    print(f"❌ Error inesperado: {type(e).__name__}: {e}")
    print("\n🔍 Depuración: estructura de la tarea actual")
    try:
        debug_resp = requests.get(API_URL, timeout=5)
        print(json.dumps(debug_resp.json(), indent=2, ensure_ascii=False)[:500] + "...")
    except:
        print("   No se pudo obtener estructura para debugging")