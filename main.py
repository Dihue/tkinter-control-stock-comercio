"""
Sistema de Control de Stock - Ferretería
Versión 0.1.0
"""

import tkinter as tk
from tkinter import ttk

import time

class FerreteriaApp:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Sistema de Control de Stock - Ferretería")
        self.ventana.geometry("800x600")

        # Configuración del estilo
        self.ventana.config(bg="#f0f0f0")

        # Crear la barra de menú
        self.crear_menu()

        # Crear área principal con tabla
        self.crear_area_principal()

        # Crear barra de estado con reloj
        self.crear_barra_estado()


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


    def crear_barra_estado(self):
        # Crea una barra de estado con reloj
        # Frame para la barra de estado
        self.barra_estado = tk.Frame(self.ventana, bg='#2c3e50', height=30)
        self.barra_estado.pack(side=tk.BOTTOM, fill=tk.X)

        self.etiqueta_reloj = tk.Label(
            self.barra_estado,
            font=('Arial', 10),
            bg='#2c3e50',
            fg='white',
            padx=10
        )
        
        self.etiqueta_reloj.pack(side=tk.RIGHT)

        # Etiqueta para información general
        self.etiqueta_info = tk.Label(
            self.barra_estado,
            text='Sistema de Control de Stock',
            font=('Arial', 10),
            bg='#2c3e50',
            fg='white',
            padx=10
        )
    
        self.etiqueta_info.pack(side=tk.LEFT)
    
        # Iniciar actualización del reloj
        self.actualizar_reloj()


    def actualizar_reloj(self):
        # Actualiza el reloj cada segundo
        tiempo_actual = time.strftime('%H:%M:%S - %d/%m/%Y')
        self.etiqueta_reloj.config(text=tiempo_actual)
        # Llamar a esta función cada 1000ms (1 segundo)
        self.ventana.after(1000, self.actualizar_reloj)


    def crear_area_principal(self):
        # Área principal para mostrar contenido
        self.frame_principal = tk.Frame(self.ventana, bg="#f0f0f0")
        self.frame_principal.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)

        # Titulo
        titulo = tk.Label(
            self.frame_principal,
            text="Inventario de Productos",
            font=("Arial", 16, "bold"),
            bg="#f0f0f0",
            fg="#2c3e50"
        )
        titulo.pack(pady=(0,10))

        # Frame para la tabla con scrollbar
        frame_tabla = tk.Frame(self.frame_principal)
        frame_tabla.pack(fill=tk.BOTH, expand=True)
    
        # Scrollbar vertical
        scrollbar_y = tk.Scrollbar(frame_tabla)
        scrollbar_y.pack(side=tk.RIGHT, fill=tk.Y)
    
        # Scrollbar horizontal
        scrollbar_x = tk.Scrollbar(frame_tabla, orient=tk.HORIZONTAL)
        scrollbar_x.pack(side=tk.BOTTOM, fill=tk.X)
    
        # Treeview para mostrar productos
        self.tabla_productos = ttk.Treeview(
            frame_tabla,
            columns=('codigo', 'nombre', 'categoria', 'stock', 'precio'),
            show='headings',
            yscrollcommand=scrollbar_y.set,
            xscrollcommand=scrollbar_x.set
        )

        # Configurar columnas
        self.tabla_productos.heading('codigo', text='Código')
        self.tabla_productos.heading('nombre', text='Nombre')
        self.tabla_productos.heading('categoria', text='Categoría')
        self.tabla_productos.heading('stock', text='Stock')
        self.tabla_productos.heading('precio', text='Precio')
        
        # Configurar ancho de columnas
        self.tabla_productos.column('codigo', width=80)
        self.tabla_productos.column('nombre', width=200)
        self.tabla_productos.column('categoria', width=120)
        self.tabla_productos.column('stock', width=80)
        self.tabla_productos.column('precio', width=100)
        
        self.tabla_productos.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Configurar scrollbars
        scrollbar_y.config(command=self.tabla_productos.yview)
        scrollbar_x.config(command=self.tabla_productos.xview)


    def ejecutar(self):
        self.ventana.mainloop()


if __name__ == "__main__":
    ventana = tk.Tk()
    app = FerreteriaApp(ventana)
    app.ejecutar()