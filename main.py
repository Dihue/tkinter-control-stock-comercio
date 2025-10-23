"""
Sistema de Control de Stock - Ferretería
Versión 0.1.0
"""

import tkinter as tk
from tkinter import ttk

class FerreteriaApp:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Sistema de Control de Stock - Ferretería")
        self.ventana.geometry("800x600")

        # Configuración del estilo
        self.ventana.config(bg="#f0f0f0")

        # Crear la barra de menú
        self.crear_menu()


    def crear_menu(self):
        # Crea la barra de menú principal
        barra_menu = tk.Menu(self.ventana)
        self.ventana.config(menu=barra_menu)

        # Menú Archivo
        menu_archivo = tk.Menu(barra_menu, tearoff=0)
        barra_menu.add_cascade(label="Archivo", menu=menu_archivo)
        menu_archivo.add_command(label="Nuevo Producto")
        menu_archivo.add_command(label="Guardar")
        menu_archivo.add_separator()
        menu_archivo.add_command(label="Salir", command=self.ventana.quit)

        # Menú Productos
        menu_productos = tk.Menu(barra_menu, tearoff=0)
        barra_menu.add_cascade(label='Productos', menu=menu_productos)
        menu_productos.add_command(label='Agregar')
        menu_productos.add_command(label='Modificar')
        menu_productos.add_command(label='Eliminar')

        # Menú Reportes
        menu_reportes = tk.Menu(barra_menu, tearoff=0)
        barra_menu.add_cascade(label='Reportes', menu=menu_reportes)
        menu_reportes.add_command(label='Stock Bajo')
        menu_reportes.add_command(label='Inventario Completo')

        # Menú Ayuda
        menu_ayuda = tk.Menu(barra_menu, tearoff=0)
        barra_menu.add_cascade(label='Ayuda', menu=menu_ayuda)
        menu_ayuda.add_command(label='Acerca de')


    def ejecutar(self):
        self.ventana.mainloop()


if __name__ == "__main__":
    ventana = tk.Tk()
    app = FerreteriaApp(ventana)
    app.ejecutar()