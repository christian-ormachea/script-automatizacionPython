import os
import subprocess
import sys

DIRECTORIO_SCRIPTS = os.path.dirname(os.path.abspath(__file__))


def ejecutar_script(nombre_script):
    ruta_completa = os.path.join(DIRECTORIO_SCRIPTS, nombre_script)
    print(f"\n{'='*45}")
    print(f"  ▶ Ejecutando: {ruta_completa}")
    print(f"{'='*45}\n")
    try:
        resultado = subprocess.run([sys.executable, ruta_completa], check=True, capture_output=True, text=True)
        print(resultado.stdout)
        print(f"✅ {ruta_completa} finalizado correctamente.")
    except subprocess.CalledProcessError as e:
        print(f"❌ Error al ejecutar {ruta_completa}: {e}")
        print(f"Salida de error:\n{e.stderr}")
        
if __name__ == "__main__":
    print("\n🚀 Iniciando script principal de Chuuky's PC...\n")
    ejecutar_script('limpiador_apts.py')
    ejecutar_script('organizador_descargas.py')
    print("\n🎉 ¡Todo listo! Scripts ejecutados correctamente.\n")