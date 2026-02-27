import os
import shutil

path = os.path.expanduser("~/Descargas")
destinos = {
    "Documentos": [".pdf", ".docx", ".txt", ".xlsx"],
    "Imagenes": [".jpg", ".jpeg", ".png", ".gif"],
    "Instaladores": [".deb", ".iso", ".exe", ".appimage"],
    "Comprimidos": [".zip", ".tar.gz", ".rar"]
}

print("📁 Organizando carpeta Descargas...")
movidos = 0

for archivo in os.listdir(path):
    ruta_archivo = os.path.join(path, archivo)
    if os.path.isfile(ruta_archivo):
        nombre, ext = os.path.splitext(archivo)
        for carpeta, extensiones in destinos.items():
            if ext.lower() in extensiones:
                ruta_destino = os.path.join(path, carpeta)
                os.makedirs(ruta_destino, exist_ok=True)
                shutil.move(ruta_archivo, os.path.join(ruta_destino, archivo))
                print(f"  → {archivo}  ➜  {carpeta}/")
                movidos += 1

if movidos == 0:
    print("  ✨ No había archivos para mover, todo ya estaba ordenado.")
else:
    print(f"\n✅ {movidos} archivo(s) organizados correctamente.")