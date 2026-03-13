from tkinter import *
raiz=Tk()
raiz.title("Regristo de Datos")
#raiz.resizable(False, False)
#raiz.geometry("550x350")
#(Ancho, Alto)

miFrame=Frame()
miFrame.pack(fill="both", expand="True")
miFrame.config(bg="white")
miFrame=Frame(raiz, width=650, height=450)
miFrame.config(bd=20)
miFrame.config(relief="sunken")
miFrame.config(cursor="cross")
miFrame.pack()

miNombre=StringVar()

miLabel=Label(miFrame, text="CREAR USUARIO")
miLabel.place(x=120, y=0)

cuadroNombre1=Entry(miFrame, textvariable=miNombre)
cuadroNombre1.grid(row=1, column=1,padx= 15, pady=15)
cuadroNombre1.config(justify="center")

cuadroNombre2=Entry(miFrame)
cuadroNombre2.grid(row=2, column=1,padx= 15, pady=15)
cuadroNombre2.config(justify="center")

cuadroApellido1=Entry(miFrame)
cuadroApellido1.grid(row=3, column=1,padx= 15, pady=15)
cuadroApellido1.config(justify="center")

cuadroApellido2=Entry(miFrame)
cuadroApellido2.grid(row=4, column=1,padx= 15, pady=15)
cuadroApellido2.config(justify="center")

cuadroFechan=Entry(miFrame)
cuadroFechan.grid(row=5, column=1,padx= 15, pady=15)
cuadroFechan.config(justify="center")

cuadroid=Entry(miFrame)
cuadroid.grid(row=6, column=1,padx= 15, pady=15)
cuadroid.config(justify="center")

miSexo = StringVar()
miSexo.set("Masculino")

cuadroSexo = OptionMenu(miFrame, miSexo, "Masculino", "Femenino")
cuadroSexo.grid(row=7, column=1, padx=15, pady=15)

cuadroTelefono=Entry(miFrame)
cuadroTelefono.grid(row=8, column=1,padx= 15, pady=15)
cuadroTelefono.config(justify="center")

#----------------------------------------------------------------------------------------------------

nombre1Label=Label(miFrame, text="Nombre1: ")
nombre1Label.grid(row=1, column=0,padx= 15, pady=15)

nombre2Label=Label(miFrame, text="Nombre2: ")
nombre2Label.grid(row=2, column=0,padx= 15, pady=15)

apellido1Label=Label(miFrame, text="Apellido1: ")
apellido1Label.grid(row=3, column=0,padx= 15, pady=15)

apellido2Label=Label(miFrame, text="Apellido2: ")
apellido2Label.grid(row=4, column=0,padx= 15, pady=15)

fechanLabel=Label(miFrame, text="Fecha de Nacimiento:: ")
fechanLabel.grid(row=5, column=0,padx= 15, pady=15)

idLabel=Label(miFrame, text="ID: ")
idLabel.grid(row=6, column=0,padx= 15, pady=15)

sexoLabel=Label(miFrame, text="Sexo: ")
sexoLabel.grid(row=7, column=0,padx= 15, pady=15)

telefonoLabel=Label(miFrame, text="Telefono: ")
telefonoLabel.grid(row=8, column=0,padx= 15, pady=15)

#----------------------------------------------------------------------


global btnGuardar, btnEditar, btnEliminar, btnBuscar

btnGuardar = Button(miFrame,text="Guardar", width=10)
btnGuardar.grid(row=9, column=0)

btnEditar = Button(miFrame,text="Editar", width=10)
btnEditar.grid(row=9, column=1)

btnEliminar = Button(miFrame,text="Eliminar", width=10)
btnEliminar.grid(row=10, column=0)

btnBuscar = Button(miFrame,text="Buscar", width=10)
btnBuscar.grid(row=10, column=1)

def obtener_campos():
    return {
        "nombre1": cuadroNombre1.get(),
        "nombre2": cuadroNombre2.get(),
        "apellido1": cuadroApellido1.get(),
        "apellido2": cuadroApellido2.get(),
        "fecha": cuadroFechan.get(),
        "id": cuadroid.get(),
        "sexo": miSexo.get(),
        "telefono": cuadroTelefono.get()
    }

def limpiar_campos():
    cuadroNombre1.delete(0, END)
    cuadroNombre2.delete(0, END)
    cuadroApellido1.delete(0, END)
    cuadroApellido2.delete(0, END)
    cuadroFechan.delete(0, END)
    cuadroid.delete(0, END)
    cuadroTelefono.delete(0, END)
    
    miSexo.set("Masculino")
    
def mostrar_persona(persona):
    limpiar_campos()  # Limpia los campos antes de mostrar los datos

    cuadroNombre1.insert(0, persona["nombre1"])
    cuadroNombre2.insert(0, persona["nombre2"])
    cuadroApellido1.insert(0, persona["apellido1"])
    cuadroApellido2.insert(0, persona["apellido2"])
    cuadroFechan.insert(0, persona["fecha"])
    cuadroid.insert(0, persona["id"])
    miSexo.set(persona["sexo"])
    cuadroTelefono.insert(0, persona["telefono"])
