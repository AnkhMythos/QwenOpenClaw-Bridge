"""
Control Android mínimo con scrcpy + ADB
Requisitos:
  1. Teléfono Android con modo desarrollador + USB debugging activado
  2. ADB instalado (platform-tools)
  3. scrcpy instalado: winget install scrcpy (o desde GitHub)
"""

import subprocess
import time
import json
from datetime import datetime

class AndroidController:
    def __init__(self):
        self.device_id = None
    
    def check_device(self):
        """Verificar si hay dispositivo Android conectado"""
        result = subprocess.run(
            ["adb", "devices"],
            capture_output=True,
            text=True
        )
        lines = result.stdout.strip().split("\n")
        devices = [line.split("\t")[0] for line in lines[1:] if "\tdevice" in line]
        
        if devices:
            self.device_id = devices[0]
            print(f"✅ Dispositivo encontrado: {self.device_id}")
            return True
        else:
            print("❌ No se encontró dispositivo Android")
            print("   Consejos:")
            print("   - Activa 'Opciones de desarrollador' en tu teléfono")
            print("   - Activa 'Depuración USB'")
            print("   - Conecta por USB y acepta la autorización en el teléfono")
            return False
    
    def open_app(self, package_name):
        """Abrir app por package name"""
        if not self.device_id:
            if not self.check_device():
                return False
        
        cmd = f"adb -s {self.device_id} shell monkey -p {package_name} -c android.intent.category.LAUNCHER 1"
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        
        if result.returncode == 0:
            print(f"✅ App '{package_name}' abierta")
            return True
        else:
            print(f"❌ Error al abrir app: {result.stderr}")
            return False
    
    def tap(self, x, y):
        """Toque en coordenadas (requiere scrcpy visible)"""
        cmd = f"adb -s {self.device_id} shell input tap {x} {y}"
        subprocess.run(cmd, shell=True)
        print(f"👆 Toque en ({x}, {y})")
    
    def swipe(self, x1, y1, x2, y2, duration=300):
        """Deslizar"""
        cmd = f"adb -s {self.device_id} shell input swipe {x1} {y1} {x2} {y2} {duration}"
        subprocess.run(cmd, shell=True)
        print(f"👆 Deslizar de ({x1},{y1}) a ({x2},{y2})")

# Uso demo
if __name__ == "__main__":
    controller = AndroidController()
    
    if controller.check_device():
        print("\n📌 Ejemplo: Abrir TikTok")
        controller.open_app("com.zhiliaoapp.musically")
        
        print("\n📌 Esperando 3 segundos para que cargue...")
        time.sleep(3)
        
        print("\n📌 Ejemplo: Deslizar para scrollear feed")
        controller.swipe(500, 1500, 500, 500, 300)
        
        print("\n✅ Prototipo mínimo ejecutado")
        print("💡 Nota: Para control remoto real, necesitas Tailscale + scrcpy en modo servidor")