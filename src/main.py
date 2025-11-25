#aplicion principal-una ventana
import tkinter as tk
from tkinter import messagebox
from directorio import inicializar_csv, guardar_persona

ventana = None
entrada_nombre = None
entrada_numero = None
etiqueta_estado = None
agregar_personas = None
agregar_campos = None

def limpiar_campos():
    entrada_nombre.delete(0, tk.END)
    entrada_numero.delete(0, tk.END)
    etiqueta_estado.config(text="")
    entrada_nombre.focus()

def agregar_persona():
    global etiqueta_estado
    print("Entra a la funcion agregar persona")
    nombre =  entrada_nombre.get()
    numero =  entrada_numero.get()
    print(nombre, numero)
    
    if not nombre or not numero:
        messagebox.showwarning("Error","Debes llenar ambos campos")
        
    if guardar_persona(nombre, numero):
        etiqueta_estado.config(text=f"Agregar: {nombre}")
        entrada_nombre.delete(0, tk.END)
        entrada_numero.delete(0, tk.END)
        ventana.after(5000, lambda: etiqueta_estado.config (text=""))
    else:
        messagebox.showerror("Error", "No se pudo guardar")

def construir_interfaz():
    global ventana, entrada_nombre, entrada_numero, etiqueta_estado
    ventana = tk.Tk()
    ventana.title("Directorio")
    
    etiqueta_estado = tk.Label(ventana, text="")
    etiqueta_estado.pack()
    
    etiqueta_nombre = tk.Label(ventana, text="Nombre:")
    etiqueta_nombre.pack()
    entrada_nombre = tk.Entry(ventana)
    entrada_nombre.pack()
    
    etiqueta_numero = tk.Label(ventana, text="Numero:")
    etiqueta_numero.pack()
    entrada_numero = tk.Entry(ventana)
    entrada_numero.pack()
    
    boton_agregar = tk.Button(ventana, text="Agregar persona",command=agregar_persona)
    boton_agregar.pack()
    
    boton_Limpiar = tk.Button(ventana, text="limpiar campo",command=agregar_campos)
    boton_Limpiar.pack()

    
def main():
    inicializar_csv()
    construir_interfaz()
    ventana.mainloop()
    
if __name__ == "__main__":
    main()