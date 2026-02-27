import os
import subprocess
import sys

def ejecutar_script(nombre_script):
    print(f"\n{'='*45}")
    print(f"  ▶ Ejecutando: {nombre_script}")
    print(f"{'='*45}\n")
    try:
        resultado = subprocess.run([sys.executable, nombre_script], check=True, capture_output=True, text=True)
        print(resultado.stdout)
        print(f"✅ {nombre_script} finalizado correctamente.")
    except subprocess.CalledProcessError as e:
        print(f"❌ Error al ejecutar {nombre_script}: {e}")
        print(f"Salida de error:\n{e.stderr}")
        
if __name__ == "__main__":
    print("\n🚀 Iniciando script principal de Chuuky's PC...\n")
    ejecutar_script('limpiador_apts.py')
    ejecutar_script('organizador_descargas.py')
    print("\n🎉 ¡Todo listo! Scripts ejecutados correctamente.\n")