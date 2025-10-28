"""Módulo de gestión de base de datos"""

import sqlite3
from tkinter import messagebox

class Database:
    def __init__(self, db_name='ferreteria.db'):
        """Inicializa la conexión a la base de datos"""
        self.db_name = db_name
        self.crear_tabla()
    

    def conectar(self):
        """Establece conexión con la base de datos"""
        try:
            conn = sqlite3.connect(self.db_name)
            return conn
        except sqlite3.Error as e:
            messagebox.showerror('Error de Base de Datos', f'Error al conectar: {e}')
            return None
    

    def crear_tabla(self):
        """Crea la tabla de productos si no existe"""
        conn = self.conectar()
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute('''
                    CREATE TABLE IF NOT EXISTS productos (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        codigo TEXT UNIQUE NOT NULL,
                        nombre TEXT NOT NULL,
                        categoria TEXT NOT NULL,
                        stock INTEGER NOT NULL,
                        precio REAL NOT NULL,
                        fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                    )
                ''')
                conn.commit()
                conn.close()
            except sqlite3.Error as e:
                messagebox.showerror('Error', f'Error al crear tabla: {e}')
                if conn:
                    conn.close()
    

    def insertar_producto(self, codigo, nombre, categoria, stock, precio):
        """Inserta un nuevo producto"""
        conn = self.conectar()
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute('''
                    INSERT INTO productos (codigo, nombre, categoria, stock, precio)
                    VALUES (?, ?, ?, ?, ?)
                ''', (str(codigo), nombre, categoria, int(stock), float(precio)))  # <-- str(codigo)
                conn.commit()
                conn.close()
                return True
            except sqlite3.IntegrityError:
                messagebox.showerror('Error', f'El código "{codigo}" ya existe')
                conn.close()
                return False
            except sqlite3.Error as e:
                messagebox.showerror('Error', f'Error al insertar: {e}')
                conn.close()
                return False
    

    def obtener_productos(self):
        """Obtiene todos los productos"""
        conn = self.conectar()
        if conn:
            try:
                cursor = conn.cursor()
                # Agregar 'id' a la consulta
                cursor.execute('SELECT id, codigo, nombre, categoria, stock, precio FROM productos ORDER BY nombre')
                productos = cursor.fetchall()
                conn.close()
                return productos
            except sqlite3.Error as e:
                messagebox.showerror('Error', f'Error al obtener productos: {e}')
                conn.close()
                return []


    def actualizar_producto(self, id_producto, codigo_nuevo, nombre, categoria, stock, precio):
        """Actualiza un producto existente usando su ID"""
        conn = self.conectar()
        if conn:
            try:
                cursor = conn.cursor()
                codigo_nuevo = str(codigo_nuevo)
                
                # Verificar que el código no exista en OTRO producto
                cursor.execute('SELECT id FROM productos WHERE codigo = ? AND id != ?', (codigo_nuevo, id_producto))
                if cursor.fetchone():
                    messagebox.showerror('Error', f'El código "{codigo_nuevo}" ya existe')
                    conn.close()
                    return False
                
                cursor.execute('''
                    UPDATE productos 
                    SET codigo = ?, nombre = ?, categoria = ?, stock = ?, precio = ?
                    WHERE id = ?
                ''', (codigo_nuevo, nombre, categoria, int(stock), float(precio), id_producto))
                
                filas_afectadas = cursor.rowcount
                print(f"Filas afectadas: {filas_afectadas}")
                
                conn.commit()
                conn.close()
                return True
            except sqlite3.Error as e:
                print(f"ERROR SQL: {e}")
                messagebox.showerror('Error', f'Error al actualizar: {e}')
                conn.close()
                return False


    def eliminar_producto(self, id_producto):
        """Elimina un producto usando su ID"""
        conn = self.conectar()
        if conn:
            try:
                cursor = conn.cursor()                
                cursor.execute('DELETE FROM productos WHERE id = ?', (id_producto,))
                
                filas_afectadas = cursor.rowcount
                print(f"Filas eliminadas: {filas_afectadas}")
                
                conn.commit()
                conn.close()
                return True
            except sqlite3.Error as e:
                print(f"ERROR SQL: {e}")
                messagebox.showerror('Error', f'Error al eliminar: {e}')
                conn.close()
                return False
    

    def buscar_productos(self, termino):
        """Busca productos por código o nombre"""
        conn = self.conectar()
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute('''
                    SELECT codigo, nombre, categoria, stock, precio 
                    FROM productos 
                    WHERE codigo LIKE ? OR nombre LIKE ?
                    ORDER BY nombre
                ''', (f'%{termino}%', f'%{termino}%'))
                productos = cursor.fetchall()
                conn.close()
                return productos
            except sqlite3.Error as e:
                messagebox.showerror('Error', f'Error en búsqueda: {e}')
                conn.close()
                return []
    
    
    def obtener_stock_bajo(self, minimo=10):
        """Obtiene productos con stock bajo"""
        conn = self.conectar()
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute('''
                    SELECT codigo, nombre, categoria, stock, precio 
                    FROM productos 
                    WHERE stock <= ?
                    ORDER BY stock
                ''', (minimo,))
                productos = cursor.fetchall()
                conn.close()
                return productos
            except sqlite3.Error as e:
                messagebox.showerror('Error', f'Error al consultar stock: {e}')
                conn.close()
                return []