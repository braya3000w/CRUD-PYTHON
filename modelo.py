import json
import os

archivo = "agenda.json"

# Crear archivo si no existe
if not os.path.exists(archivo):
    with open(archivo, "w") as f:
        json.dump([], f)

def leer():
    try:
        with open(archivo, "r") as f:
            return json.load(f)
    except:
        return []

def guardar(persona):
    datos = leer()
    datos.append(persona)
    with open(archivo, "w") as f:
        json.dump(datos, f, indent=4)

def eliminar(id_buscar):
    id_buscar = id_buscar.strip()
    datos = leer()
    datos = [p for p in datos if p["id"].strip() != id_buscar]
    with open(archivo, "w") as f:
        json.dump(datos, f, indent=4)

def buscar(id_buscar):
    id_buscar = id_buscar.strip()
    datos = leer()
    for persona in datos:
        if persona["id"].strip() == id_buscar:
            return persona
    return None

def editar(id_buscar, nuevos_datos):
    id_buscar = id_buscar.strip()
    datos = leer()
    for p in datos:
        if p["id"].strip() == id_buscar:
            p.update(nuevos_datos)
    with open(archivo, "w") as f:
        json.dump(datos, f, indent=4)