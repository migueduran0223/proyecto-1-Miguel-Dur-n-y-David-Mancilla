import json
import os

USUARIOS = "usuarios.json"
ARCHIVO  = "gastos.json"

def cargar_usuarios():
    if os.path.exists(USUARIOS):
        with open(USUARIOS, "r") as f:
            return json.load(f)
    return {}

def guardar_usuarios(usuarios):
    with open(USUARIOS, "w") as f:
        json.dump(usuarios, f, indent=4)

def cargar_datos():
    if os.path.exists(ARCHIVO):
        try:
            with open(ARCHIVO, "r") as f:
                datos = json.load(f)
                return datos if isinstance(datos, dict) else {"gastos": []}
        except json.JSONDecodeError:
            return {"gastos": []}
    return {"gastos": []}

def guardar_datos(datos):
    with open(ARCHIVO, "w") as f:
        json.dump(datos, f, indent=4)
    print("  Datos guardados.")