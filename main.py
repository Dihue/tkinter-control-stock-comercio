"""
Sistema de Control de Stock - Ferretería
Versión 0.1.0
"""

import tkinter as tk
from tkinter import ttk, messagebox
from database import Database

import time

class FerreteriaApp:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title('Control de Stock - Ferretería')
        self.ventana.geometry('800x600')
        
        # Configurar el estilo
        self.ventana.config(bg='#f0f0f0')
        
        # Inicializar base de datos
        self.db = Database()
        
        # Configurar estilos visuales
        self.configurar_estilos()
        
        # Crear menú
        self.crear_menu()
        
        # Crear área principal con tabla
        self.crear_area_principal()
        
        # Crear barra de estado con reloj
        self.crear_barra_estado()
        
        # Cargar productos desde la base de datos
        self.cargar_productos()


    def configurar_estilos(self):
        """Configura los estilos visuales de la aplicación"""
        style = ttk.Style()
        
        # Configurar estilo del Treeview
        style.theme_use('clam')  # Tema base
        
        # Estilo para el Treeview
        style.configure('Treeview',
                        background='white',
                        foreground='black',
                        rowheight=30,
                        fieldbackground='white',
                        borderwidth=1,
                        relief='solid',
                        font=('Arial', 11))
        
        # Estilo para las cabeceras
        style.configure('Treeview.Heading',
                        background='#3498db',
                        foreground='white',
                        font=('Arial', 10, 'bold'),
                        borderwidth=1,
                        relief='raised')
        
        # Cambiar color al pasar el mouse
        style.map('Treeview.Heading',
                background=[('active', '#2980b9')])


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
        menu_reportes.add_command(label='Stock Bajo', command=self.mostrar_stock_bajo)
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
        """Crea el área principal con la tabla de productos y panel lateral"""
        # Frame contenedor principal
        self.frame_principal = tk.Frame(self.ventana, bg='#f0f0f0')
        self.frame_principal.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # PANEL LATERAL IZQUIERDO
        self.crear_panel_lateral()
        
        # ÁREA DE TABLA (DERECHA)
        frame_derecha = tk.Frame(self.frame_principal, bg='#f0f0f0')
        frame_derecha.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(10, 0))

        # Título
        titulo = tk.Label(
            frame_derecha,
            text='Inventario de Productos',
            font=('Arial', 16, 'bold'),
            bg='#f0f0f0',
            fg='#2c3e50'
        )
        titulo.pack(pady=(0, 10))

        # Frame de búsqueda
        frame_busqueda = tk.Frame(frame_derecha, bg='#f0f0f0')
        frame_busqueda.pack(fill=tk.X, pady=(0, 10))

        tk.Label(
            frame_busqueda,
            text='Buscar:',
            font=('Arial', 10, 'bold'),
            bg='#f0f0f0'
        ).pack(side=tk.LEFT, padx=(0, 5))

        self.entrada_busqueda = tk.Entry(
            frame_busqueda,
            font=('Arial', 10),
            width=30
        )
        self.entrada_busqueda.pack(side=tk.LEFT, padx=(0, 5))

        # Vincular evento de escritura para búsqueda en tiempo real
        self.entrada_busqueda.bind('<KeyRelease>', self.buscar_productos)

        boton_limpiar_busqueda = tk.Button(
            frame_busqueda,
            text='Limpiar',
            command=self.limpiar_busqueda,
            bg='#95a5a6',
            fg='white',
            font=('Arial', 9, 'bold'),
            cursor='hand2',
            relief=tk.FLAT,
            padx=10,
            pady=3
        )
        boton_limpiar_busqueda.pack(side=tk.LEFT)

        # Etiqueta de resultados
        self.etiqueta_resultados = tk.Label(
            frame_busqueda,
            text='',
            font=('Arial', 9, 'italic'),
            bg='#f0f0f0',
            fg='#7f8c8d'
        )
        self.etiqueta_resultados.pack(side=tk.LEFT, padx=(10, 0))
        
        # Frame para la tabla con scrollbar
        frame_tabla = tk.Frame(frame_derecha, relief=tk.SUNKEN, bd=2)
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

        # Configurar para mostrar líneas de cuadrícula
        self.tabla_productos.configure(style='Treeview')
        
        # Vincular evento de selección
        self.tabla_productos.bind('<<TreeviewSelect>>', self.cargar_producto_seleccionado)

        # Configurar columnas
        self.tabla_productos.heading('codigo', text='Código')
        self.tabla_productos.heading('nombre', text='Nombre')
        self.tabla_productos.heading('categoria', text='Categoría')
        self.tabla_productos.heading('stock', text='Stock')
        self.tabla_productos.heading('precio', text='Precio')
        
        # Configurar ancho y alineación de columnas
        self.tabla_productos.column('codigo', width=80, anchor='center')
        self.tabla_productos.column('nombre', width=200, anchor='w')
        self.tabla_productos.column('categoria', width=120, anchor='center')
        self.tabla_productos.column('stock', width=80, anchor='center')
        self.tabla_productos.column('precio', width=100, anchor='e')

        # Configurar colores alternados para las filas
        self.tabla_productos.tag_configure('oddrow', background='#f8f9fa')
        self.tabla_productos.tag_configure('evenrow', background='#e9ecef')
        
        self.tabla_productos.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Configurar scrollbars
        scrollbar_y.config(command=self.tabla_productos.yview)
        scrollbar_x.config(command=self.tabla_productos.xview)


    def crear_panel_lateral(self):
        """Crea el panel lateral para gestión de productos"""
        # Frame del panel lateral
        panel = tk.Frame(self.frame_principal, bg='white', width=280, relief=tk.RAISED, bd=2)
        panel.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        panel.pack_propagate(False)  # Mantener el ancho fijo
        
        # Título del panel
        titulo_panel = tk.Label(
            panel,
            text='Gestión de Productos',
            font=('Arial', 12, 'bold'),
            bg='#3498db',
            fg='white',
            pady=10
        )
        titulo_panel.pack(fill=tk.X)
        
        # Frame para los campos de entrada
        frame_campos = tk.Frame(panel, bg='white', padx=10, pady=10)
        frame_campos.pack(fill=tk.BOTH, expand=True)
        
        # Campo: Código
        tk.Label(frame_campos, text='Código:', bg='white', font=('Arial', 9, 'bold')).pack(anchor='w')
        self.entrada_codigo = tk.Entry(frame_campos, font=('Arial', 10))
        self.entrada_codigo.pack(fill=tk.X, pady=(0, 10))
        
        # Campo: Nombre
        tk.Label(frame_campos, text='Nombre:', bg='white', font=('Arial', 9, 'bold')).pack(anchor='w')
        self.entrada_nombre = tk.Entry(frame_campos, font=('Arial', 10))
        self.entrada_nombre.pack(fill=tk.X, pady=(0, 10))
        
        # Campo: Categoría
        tk.Label(frame_campos, text='Categoría:', bg='white', font=('Arial', 9, 'bold')).pack(anchor='w')
        self.entrada_categoria = ttk.Combobox(
            frame_campos,
            font=('Arial', 10),
            values=['Herramientas', 'Electricidad', 'Plomería', 'Pintura', 'Construcción', 'Otros'],
            state='readonly'
        )
        self.entrada_categoria.pack(fill=tk.X, pady=(0, 10))
        
        # Campo: Stock
        tk.Label(frame_campos, text='Stock:', bg='white', font=('Arial', 9, 'bold')).pack(anchor='w')
        self.entrada_stock = tk.Entry(frame_campos, font=('Arial', 10))
        self.entrada_stock.pack(fill=tk.X, pady=(0, 10))
        
        # Campo: Precio
        tk.Label(frame_campos, text='Precio:', bg='white', font=('Arial', 9, 'bold')).pack(anchor='w')
        self.entrada_precio = tk.Entry(frame_campos, font=('Arial', 10))
        self.entrada_precio.pack(fill=tk.X, pady=(0, 10))
        
        # Frame para botones
        frame_botones = tk.Frame(frame_campos, bg='white')
        frame_botones.pack(fill=tk.X, pady=(10, 0))
        
        # Botón Agregar
        self.boton_agregar = tk.Button(
            frame_botones,
            text='Agregar',
            command=self.agregar_producto,
            bg='#27ae60',
            fg='white',
            font=('Arial', 10, 'bold'),
            cursor='hand2',
            relief=tk.FLAT,
            padx=10,
            pady=5
        )
        self.boton_agregar.pack(fill=tk.X, pady=(0, 5))
        
        # Botón Modificar
        self.boton_modificar = tk.Button(
            frame_botones,
            text='Modificar',
            command=self.modificar_producto,
            bg='#f39c12',
            fg='white',
            font=('Arial', 10, 'bold'),
            cursor='hand2',
            relief=tk.FLAT,
            padx=10,
            pady=5
        )
        self.boton_modificar.pack(fill=tk.X, pady=(0, 5))
        
        # Botón Eliminar
        self.boton_eliminar = tk.Button(
            frame_botones,
            text='Eliminar',
            command=self.eliminar_producto,
            bg='#e74c3c',
            fg='white',
            font=('Arial', 10, 'bold'),
            cursor='hand2',
            relief=tk.FLAT,
            padx=10,
            pady=5
        )
        self.boton_eliminar.pack(fill=tk.X, pady=(0, 5))
        
        # Botón Limpiar
        self.boton_limpiar = tk.Button(
            frame_botones,
            text='Limpiar Campos',
            command=self.limpiar_campos,
            bg='#95a5a6',
            fg='white',
            font=('Arial', 10, 'bold'),
            cursor='hand2',
            relief=tk.FLAT,
            padx=10,
            pady=5
        )
        self.boton_limpiar.pack(fill=tk.X)


    def agregar_producto(self):
        """Agrega un producto a la tabla y base de datos"""
        codigo = self.entrada_codigo.get().strip()  # <-- Mantener como string
        nombre = self.entrada_nombre.get().strip()
        categoria = self.entrada_categoria.get()
        stock = self.entrada_stock.get().strip()
        precio = self.entrada_precio.get().strip()
        
        # Validación básica
        if not codigo or not nombre or not categoria or not stock or not precio:
            messagebox.showwarning('Campos vacíos', 'Todos los campos son obligatorios')
            return
        
        # Validar que stock sea número entero
        try:
            stock = int(stock)
        except ValueError:
            messagebox.showerror('Error', 'Stock debe ser un número entero')
            return
        
        # Validar y convertir precio (permitir coma como decimal)
        try:
            precio_limpio = precio.replace('.', '').replace(',', '.')  # Convertir formato local a formato estándar
            precio = float(precio_limpio)
        except ValueError:
            messagebox.showerror('Error', 'Precio debe ser un número decimal válido')
            return
        
        # Insertar en la base de datos (código se mantiene como string con ceros)
        if self.db.insertar_producto(codigo, nombre, categoria, stock, precio):
            # Recargar productos
            self.cargar_productos()
            # Limpiar campos
            self.limpiar_campos()
            self.actualizar_info_barra(f'Producto "{nombre}" agregado correctamente')


    def modificar_producto(self):
        """Modifica el producto seleccionado en la tabla y base de datos"""
        seleccion = self.tabla_productos.selection()
        
        if not seleccion:
            messagebox.showwarning('Sin selección', 'Selecciona un producto para modificar')
            return
        
        # El ID del item es el ID de la base de datos
        id_producto = int(seleccion[0])
        
        # Obtener valores de los campos
        codigo_nuevo = self.entrada_codigo.get().strip()  # <-- Mantener como string
        nombre = self.entrada_nombre.get().strip()
        categoria = self.entrada_categoria.get()
        stock = self.entrada_stock.get().strip()
        precio = self.entrada_precio.get().strip()
        
        # Validación básica
        if not codigo_nuevo or not nombre or not categoria or not stock or not precio:
            messagebox.showwarning('Campos vacíos', 'Todos los campos son obligatorios')
            return
        
        # Validar que stock sea número entero
        try:
            stock = int(stock)
        except ValueError:
            messagebox.showerror('Error', 'Stock debe ser un número entero')
            return
        
        # Validar y convertir precio (permitir coma como decimal)
        try:
            precio_limpio = precio.replace('.', '').replace(',', '.')  # Convertir formato local a formato estándar
            precio = float(precio_limpio)
        except ValueError:
            messagebox.showerror('Error', 'Precio debe ser un número decimal válido')
            return
        
        # Actualizar en la base de datos usando el ID
        if self.db.actualizar_producto(id_producto, codigo_nuevo, nombre, categoria, stock, precio):
            self.cargar_productos()
            self.limpiar_campos()
            self.actualizar_info_barra(f'Producto "{nombre}" modificado correctamente')


    def eliminar_producto(self):
        """Elimina el producto seleccionado de la tabla y base de datos"""
        seleccion = self.tabla_productos.selection()
        
        if not seleccion:
            messagebox.showwarning('Sin selección', 'Selecciona un producto para eliminar')
            return
        
        # El ID del item es el ID de la base de datos
        id_producto = int(seleccion[0])
        
        # Obtener datos del producto para mostrar en el mensaje
        item = self.tabla_productos.item(seleccion[0])
        nombre = item['values'][1]  # El nombre ahora está en la posición 1 (después del código)
        
        # Confirmar eliminación
        respuesta = messagebox.askyesno(
            'Confirmar eliminación',
            f'¿Estás seguro de eliminar el producto "{nombre}"?'
        )
        
        if respuesta:
            # Eliminar de la base de datos usando el ID
            if self.db.eliminar_producto(id_producto):
                # Recargar productos
                self.cargar_productos()
                self.limpiar_campos()
                self.actualizar_info_barra(f'Producto "{nombre}" eliminado correctamente')


    def cargar_productos(self):
        """Carga todos los productos desde la base de datos"""
        # Limpiar tabla
        for item in self.tabla_productos.get_children():
            self.tabla_productos.delete(item)
        
        # Obtener productos de la base de datos
        productos = self.db.obtener_productos()
        
        # Insertar en la tabla con formato
        for index, producto in enumerate(productos):
            # producto = (id, codigo, nombre, categoria, stock, precio)
            id_producto = producto[0]
            codigo = producto[1]
            nombre = producto[2]
            categoria = producto[3]
            stock = producto[4]
            precio = producto[5]
            
            # Formatear precio con signo $
            precio_formateado = self.formatear_precio(precio)
            
            # Determinar tag para color alternado
            tag = 'evenrow' if index % 2 == 0 else 'oddrow'
            
            # Insertar con formato
            self.tabla_productos.insert(
                '', 
                tk.END, 
                iid=str(id_producto), 
                values=(codigo, nombre, categoria, stock, precio_formateado),
                tags=(tag,)
            )
        
        # Actualizar contador
        total = len(productos)
        self.actualizar_info_barra(f'Total de productos: {total}')


    def cargar_producto_seleccionado(self, event):
        """Carga los datos del producto seleccionado en los campos"""
        seleccion = self.tabla_productos.selection()
        if seleccion:
            # Obtener el ID para buscar en la BD
            id_producto = int(seleccion[0])
            
            # Obtener datos directamente de la base de datos (sin formato)
            conn = self.db.conectar()
            if conn:
                try:
                    cursor = conn.cursor()
                    cursor.execute('SELECT codigo, nombre, categoria, stock, precio FROM productos WHERE id = ?', (id_producto,))
                    producto = cursor.fetchone()
                    conn.close()
                    
                    if producto:
                        codigo = producto[0]
                        nombre = producto[1]
                        categoria = producto[2]
                        stock = producto[3]
                        precio = producto[4]
                        
                        # Limpiar y cargar campos CON LOS DATOS ORIGINALES
                        self.limpiar_campos()
                        self.entrada_codigo.insert(0, codigo)  # Mantiene el formato original (001)
                        self.entrada_nombre.insert(0, nombre)
                        self.entrada_categoria.set(categoria)
                        self.entrada_stock.insert(0, stock)
                        self.entrada_precio.insert(0, f'{precio:.2f}'.replace('.', ','))  # Formato local pero sin $
                except Exception as e:
                    messagebox.showerror('Error', f'Error al cargar producto: {e}')
                    if conn:
                        conn.close()


    def limpiar_campos(self):
        """Limpia todos los campos de entrada"""
        self.entrada_codigo.delete(0, tk.END)
        self.entrada_nombre.delete(0, tk.END)
        self.entrada_categoria.set('')
        self.entrada_stock.delete(0, tk.END)
        self.entrada_precio.delete(0, tk.END)


    def buscar_productos(self, event=None):
        """Busca productos en tiempo real mientras se escribe"""
        termino = self.entrada_busqueda.get().strip()
        
        # Si el término está vacío, mostrar todos
        if not termino:
            self.cargar_productos()
            self.etiqueta_resultados.config(text='')
            return
        
        # Limpiar tabla
        for item in self.tabla_productos.get_children():
            self.tabla_productos.delete(item)
        
        # Buscar en la base de datos
        productos = self.db.buscar_productos(termino)
        
        # Insertar resultados con formato
        for index, producto in enumerate(productos):
            id_producto = producto[0]
            codigo = producto[1]
            nombre = producto[2]
            categoria = producto[3]
            stock = producto[4]
            precio = producto[5]
            
            # Formatear precio
            precio_formateado = self.formatear_precio(precio)
            
            # Color alternado
            tag = 'evenrow' if index % 2 == 0 else 'oddrow'
            
            # Insertar
            self.tabla_productos.insert(
                '', 
                tk.END, 
                iid=str(id_producto), 
                values=(codigo, nombre, categoria, stock, precio_formateado),
                tags=(tag,)
            )
        
        # Mostrar cantidad de resultados
        total = len(productos)
        if total == 0:
            self.etiqueta_resultados.config(text='No se encontraron resultados')
        elif total == 1:
            self.etiqueta_resultados.config(text='1 resultado encontrado')
        else:
            self.etiqueta_resultados.config(text=f'{total} resultados encontrados')


    def limpiar_busqueda(self):
        """Limpia el campo de búsqueda y muestra todos los productos"""
        self.entrada_busqueda.delete(0, tk.END)
        self.etiqueta_resultados.config(text='')
        self.cargar_productos()


    def formatear_precio(self, precio):
        """Formatea precio con separador de miles (.) y decimales (,)"""
        precio_str = f'{precio:,.2f}'
        # Invertir separadores: . para miles, , para decimales
        return f'$ {precio_str}'.replace(',', 'X').replace('.', ',').replace('X', '.')


    def mostrar_stock_bajo(self):
        """Muestra una ventana con productos de stock bajo"""
        # Crear ventana secundaria
        ventana_reporte = tk.Toplevel(self.ventana)
        ventana_reporte.title('Reporte - Stock Bajo')
        ventana_reporte.geometry('700x600')
        ventana_reporte.config(bg='#f0f0f0')
        
        # Frame superior con controles
        frame_superior = tk.Frame(ventana_reporte, bg='#f0f0f0', pady=10)
        frame_superior.pack(fill=tk.X, padx=10)
        
        tk.Label(
            frame_superior,
            text='Reporte de Stock Bajo',
            font=('Arial', 14, 'bold'),
            bg='#f0f0f0',
            fg='#2c3e50'
        ).pack(side=tk.LEFT)
        
        # Frame para control de mínimo (a la derecha)
        frame_control = tk.Frame(frame_superior, bg='#f0f0f0')
        frame_control.pack(side=tk.RIGHT)
        
        tk.Label(
            frame_control,
            text='Stock mínimo:',
            font=('Arial', 10),
            bg='#f0f0f0'
        ).pack(side=tk.LEFT, padx=(0, 5))
        
        entrada_minimo = tk.Entry(frame_control, font=('Arial', 10), width=10)
        entrada_minimo.insert(0, '10')
        entrada_minimo.pack(side=tk.LEFT)
        
        # Frame para la tabla
        frame_tabla = tk.Frame(ventana_reporte)
        frame_tabla.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))
        
        # Scrollbars
        scrollbar_y = tk.Scrollbar(frame_tabla)
        scrollbar_y.pack(side=tk.RIGHT, fill=tk.Y)
        
        scrollbar_x = tk.Scrollbar(frame_tabla, orient=tk.HORIZONTAL)
        scrollbar_x.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Tabla de productos con stock bajo
        tabla_stock_bajo = ttk.Treeview(
            frame_tabla,
            columns=('codigo', 'nombre', 'categoria', 'stock', 'precio'),
            show='headings',
            yscrollcommand=scrollbar_y.set,
            xscrollcommand=scrollbar_x.set,
            height=15
        )
        
        # Configurar columnas
        tabla_stock_bajo.heading('codigo', text='Código')
        tabla_stock_bajo.heading('nombre', text='Nombre')
        tabla_stock_bajo.heading('categoria', text='Categoría')
        tabla_stock_bajo.heading('stock', text='Stock')
        tabla_stock_bajo.heading('precio', text='Precio')
        
        tabla_stock_bajo.column('codigo', width=80, anchor='center')
        tabla_stock_bajo.column('nombre', width=200, anchor='w')
        tabla_stock_bajo.column('categoria', width=120, anchor='center')
        tabla_stock_bajo.column('stock', width=80, anchor='center')
        tabla_stock_bajo.column('precio', width=100, anchor='e')
        
        # Configurar colores (resaltar en rojo los de stock crítico)
        tabla_stock_bajo.tag_configure('critico', background='#ffebee', foreground='#c62828')
        tabla_stock_bajo.tag_configure('bajo', background='#fff3e0', foreground='#e65100')
        tabla_stock_bajo.tag_configure('normal', background='#e8f5e9', foreground='#2e7d32')
        
        tabla_stock_bajo.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        scrollbar_y.config(command=tabla_stock_bajo.yview)
        scrollbar_x.config(command=tabla_stock_bajo.xview)
        
        # Etiqueta para cuando no hay productos
        etiqueta_vacia = tk.Label(
            frame_tabla,
            text='',
            font=('Arial', 12),
            bg='white',
            fg='#27ae60'
        )
        
        # Función para cargar datos
        def cargar_stock_bajo():
            # Limpiar tabla
            for item in tabla_stock_bajo.get_children():
                tabla_stock_bajo.delete(item)
            
            # Ocultar mensaje de vacío
            etiqueta_vacia.place_forget()
            
            try:
                minimo = int(entrada_minimo.get())
            except ValueError:
                messagebox.showerror('Error', 'Ingresa un número válido')
                return
            
            # Obtener productos con stock bajo o igual al mínimo
            productos = self.db.obtener_stock_bajo(minimo)
            
            if not productos:
                etiqueta_vacia.config(text='✓ No hay productos con stock bajo o igual al mínimo especificado')
                etiqueta_vacia.place(relx=0.5, rely=0.5, anchor='center')
                etiqueta_resumen.config(text='Total de productos: 0')
                return
            
            for producto in productos:
                id_producto = producto[0]
                codigo = producto[1]
                nombre = producto[2]
                categoria = producto[3]
                stock = producto[4]
                precio = producto[5]
                
                precio_formateado = self.formatear_precio(precio)
                
                # Determinar nivel de criticidad
                if stock == 0:
                    tag = 'critico'
                elif stock < minimo:
                    tag = 'bajo'
                else:
                    tag = 'normal'
                
                tabla_stock_bajo.insert(
                    '',
                    tk.END,
                    values=(codigo, nombre, categoria, stock, precio_formateado),
                    tags=(tag,)
                )

            # Mostrar resumen con desglose
            total = len(productos)
            criticos = sum(1 for p in productos if p[4] == 0)
            bajos = sum(1 for p in productos if 0 < p[4] < minimo)
            aceptables = sum(1 for p in productos if p[4] == minimo)

            etiqueta_resumen.config(
                text=f'Total: {total} productos | Críticos: {criticos} | Bajos: {bajos} | En mínimo: {aceptables}'
            )

        # Frame inferior con botones
        frame_inferior = tk.Frame(ventana_reporte, bg='#f0f0f0', pady=10)
        frame_inferior.pack(fill=tk.X, padx=10, side=tk.BOTTOM)
        
        etiqueta_resumen = tk.Label(
            frame_inferior,
            text='',
            font=('Arial', 9, 'italic'),
            bg='#f0f0f0',
            fg='#7f8c8d'
        )
        etiqueta_resumen.pack(side=tk.LEFT)
        
        boton_actualizar = tk.Button(
            frame_inferior,
            text='Actualizar',
            command=cargar_stock_bajo,
            bg='#3498db',
            fg='white',
            font=('Arial', 10, 'bold'),
            cursor='hand2',
            relief=tk.FLAT,
            padx=15,
            pady=5
        )
        boton_actualizar.pack(side=tk.RIGHT, padx=(5, 0))
        
        boton_cerrar = tk.Button(
            frame_inferior,
            text='Cerrar',
            command=ventana_reporte.destroy,
            bg='#95a5a6',
            fg='white',
            font=('Arial', 10, 'bold'),
            cursor='hand2',
            relief=tk.FLAT,
            padx=15,
            pady=5
        )
        boton_cerrar.pack(side=tk.RIGHT)
        
        # Cargar datos iniciales
        cargar_stock_bajo()


    def actualizar_info_barra(self, mensaje):
        """Actualiza el mensaje en la barra de estado"""
        self.etiqueta_info.config(text=mensaje)


    def ejecutar(self):
        self.ventana.mainloop()


if __name__ == "__main__":
    ventana = tk.Tk()
    app = FerreteriaApp(ventana)
    app.ejecutar()