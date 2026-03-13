import vista
import modelo
from tkinter import simpledialog

def guardar():
    persona = vista.obtener_campos()
    if persona["id"].strip() == "":
        print("Debe colocar un ID")
        return
    modelo.guardar(persona)
    vista.limpiar_campos()
    print("Usuario guardado")

def eliminar():
    datos = vista.obtener_campos()
    if datos["id"].strip() == "":
        print("Debe colocar un ID para eliminar")
        return
    modelo.eliminar(datos["id"])
    vista.limpiar_campos()
    print("Usuario eliminado")

def buscar():
    # Pedimos al usuario el ID mediante un cuadro emergente
    id_buscar = simpledialog.askstring("Buscar Usuario", "Ingrese el ID del usuario:")
    if not id_buscar:
        print("No ingresó ningún ID")
        return

    persona = modelo.buscar(id_buscar)
    if persona:
        vista.mostrar_persona(persona)
        print("Usuario encontrado:", persona)
    else:
        vista.limpiar_campos()
        print("Usuario no encontrado")

def editar():
    datos = vista.obtener_campos()
    if datos["id"].strip() == "":
        print("Debe colocar un ID para editar")
        return

    persona_existente = modelo.buscar(datos["id"])
    if persona_existente:
        modelo.editar(datos["id"], datos)
        print("Usuario actualizado")
    else:
        print("No se puede editar: Usuario no encontrado")

# Conectar botones a sus funciones
vista.btnGuardar.config(command=guardar)
vista.btnEliminar.config(command=eliminar)
vista.btnBuscar.config(command=buscar)
vista.btnEditar.config(command=editar)