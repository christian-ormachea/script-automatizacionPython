#!/usr/bin/env python3

import os
import subprocess
import shutil
import pathlib

def run_command(command):
    print(f"\n{'='*45}")
    print(f"  ▶ Ejecutando: {command}")
    print(f"{'='*45}\n")
    subprocess.run(command, shell=True)
    
    
print("Iniciando mantenimiento habitual de Chuuky's pc")

run_command("sudo apt update && sudo apt upgrade -y")
run_command("sudo apt autoremove -y")
run_command("sudo apt autoclean")

trash_path = os.path.expanduser("./local/share/Trash/*")
run_command(f"rm -rf {trash_path}")

print("Sistema optimizado y limpio!")