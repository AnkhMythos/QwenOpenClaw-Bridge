"""
Genera informe técnico en Markdown desde los datos de tu API local
100% seguro: solo lectura de tu API + escritura de archivo local
"""

import requests
import json
from datetime import datetime

API_URL = "http://localhost:8000/api/v1/task/agent_frameworks_real_002"

try:
    # Leer datos de tu API local
    response = requests.get(API_URL, timeout=5)
    task_data = response.json()
    
    if task_data.get("status") != "completed":
        print("❌ La tarea aún no está completada. Ejecuta update_task_002.py primero.")
        exit(1)
    
    result = task_data["result"]
    
    # Generar informe en Markdown
    report = f"""# 📊 Informe Técnico: Frameworks de Agentes Autónomos (Febrero 2026)

*Generado el {datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')} UTC desde Qwen-OpenClaw Bridge*

## 🔎 Resumen Ejecutivo

En febrero 2026, el ecosistema de agentes autónomos ofrece frameworks maduros para **colaboración multi-agente** y **integración con herramientas**, pero **ninguno proporciona "manos" (control físico) out-of-the-box**. El control de dispositivos requiere integración manual con herramientas existentes (scrcpy, ADB, APIs IoT).

## 📈 Comparativa de Frameworks

| Framework | Stars GitHub | Madurez | Casos de Uso Recomendados | Limitaciones Clave |
|-----------|--------------|---------|---------------------------|-------------------|
"""
    
    for fw in result["frameworks_verificados"]:
        nombre = fw["nombre"]
        stars = fw["stars_github"]
        uso = fw["casos_uso_reales"].split(",")[0] if "," in fw["casos_uso_reales"] else fw["casos_uso_reales"]
        limit = fw["limitaciones_reales"][0] if fw["limitaciones_reales"] else "N/A"
        
        # Estado visual
        if "AutoGen" in nombre or "LangGraph" in nombre or "CrewAI" in nombre:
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
    
    for fuente in result["fuentes_verificables"]:
        report += f"- {fuente}\n"
    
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
- **Almacenado en**: `openclaw_bridge_db.json` (persistente en tu disco)
- **Generado por**: Qwen-OpenClaw Bridge (flujo humano-IA colaborativo)
"""

    # Guardar informe
    filename = f"informe_agentes_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}.md"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(report)
    
    print(f"✅ Informe técnico generado exitosamente:")
    print(f"   📄 {filename}")
    print(f"\n📌 Contenido resumido:")
    print(f"   - {len(result['frameworks_verificados'])} frameworks analizados")
    print(f"   - Comparativa técnica con tabla Markdown")
    print(f"   - Recomendaciones prácticas realistas")
    print(f"   - Advertencias sobre proyectos experimentales")
    print(f"\n💡 Abre el archivo en VS Code para ver el informe completo con formato.")

except requests.exceptions.ConnectionError:
    print("❌ Error: No se pudo conectar a tu API local")
    print("   ¿El servidor está corriendo? Ejecuta 'python main.py' en otra terminal")
except KeyError as e:
    print(f"❌ Error: Estructura de datos inesperada en la API: {e}")
    print("   Verifica que la tarea esté completada en http://localhost:8000/api/v1/task/agent_frameworks_real_002")
except Exception as e:
    print(f"❌ Error inesperado: {type(e).__name__}: {e}")