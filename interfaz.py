import mysql.connector
import os
from datetime import datetime, timedelta    
import tkinter as tk
from tkinter import ttk, messagebox


# Configuración de conexión a la base de datos
def conectar_db():
    try:
        return mysql.connector.connect(
            host="localhost",
            user=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASS", "MySQL0159_"),
            database="biblioteca"
        )
    except mysql.connector.Error as err:
        messagebox.showerror("Error", f"Error al conectar a la base de datos: {err}")
        return None


# Mostrar datos en Treeview
def actualizar_tabla(treeview, data, columns):
    treeview.delete(*treeview.get_children())  # Limpiar tabla
    treeview["columns"] = columns
    treeview["show"] = "headings"
    for col in columns:
        treeview.heading(col, text=col)
        treeview.column(col, anchor="center", width=150)
    for row in data:
        treeview.insert("", "end", values=row)


# Funciones para cada opción
def mostrar_libros(treeview):
    conexion = conectar_db()
    if conexion:
        try:
            with conexion.cursor() as cursor:
                cursor.execute("SELECT * FROM Libro")
                libros = cursor.fetchall()
                columns = [i[0] for i in cursor.description]
                actualizar_tabla(treeview, libros, columns)
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Error al consultar libros: {err}")
        finally:
            conexion.close()


def mostrar_usuarios(treeview):
    conexion = conectar_db()
    if conexion:
        try:
            with conexion.cursor() as cursor:
                cursor.execute("SELECT * FROM Usuario")
                usuarios = cursor.fetchall()
                columns = [i[0] for i in cursor.description]
                actualizar_tabla(treeview, usuarios, columns)
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Error al consultar usuarios: {err}")
        finally:
            conexion.close()


# Función para mostrar préstamos
def mostrar_prestamos(tabla_prestamos):
    conexion = conectar_db()
    if conexion:
        try:
            with conexion.cursor() as cursor:
                cursor.execute("""
                SELECT p.libroID, l.titulo, p.usuarioID, u.nombre, 
                       p.fechaPrestamo, p.fechaDevolucion, p.fechaLimite, p.cantidadLibros
                FROM Prestamo p
                JOIN Libro l ON p.libroID = l.libroID
                JOIN Usuario u ON p.usuarioID = u.usuarioID
                WHERE p.cantidadLibros > 0
                """)
                prestamos = cursor.fetchall()

                # Limpiar la tabla
                for item in tabla_prestamos.get_children():
                    tabla_prestamos.delete(item)

                # Insertar los préstamos en la tabla
                for prestamo in prestamos:
                    tabla_prestamos.insert("", "end", values=prestamo)
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"No se pudieron consultar los préstamos: {err}")
        finally:
            conexion.close()



def insertar_usuario(nombre, apellido, correo):
    if not nombre or not apellido or not correo:
        messagebox.showerror("Error", "Todos los campos son obligatorios.")
        return

    conexion = conectar_db()
    if conexion:
        try:
            with conexion.cursor() as cursor:
                sql = "INSERT INTO Usuario (nombre, apellido, correo) VALUES (%s, %s, %s)"
                cursor.execute(sql, (nombre, apellido, correo))
                conexion.commit()
                messagebox.showinfo("Éxito", "Usuario insertado correctamente.")
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Error al insertar usuario: {err}")
        finally:
            conexion.close()


def registrar_prestamo(libroID, usuarioID, fechaPrestamo, fechaLimite, cantidadLibros):
    # Validar formato de las fechas
    if not validar_fecha(fechaPrestamo):
        messagebox.showerror("Error", "La fecha de préstamo debe tener el formato YYYY-MM-DD.")
        return

    # Calcular la fecha de devolución (21 días después del préstamo)
    try:
        fecha_prestamo_obj = datetime.strptime(fechaPrestamo, "%Y-%m-%d")
        fecha_devolucion = fecha_prestamo_obj + timedelta(days=21)
        fechaLimite = fecha_devolucion.strftime("%Y-%m-%d")
    except ValueError:
        messagebox.showerror("Error", "La fecha de préstamo no es válida.")
        return

    if cantidadLibros <= 0:
        messagebox.showerror("Error", "La cantidad de libros debe ser mayor a 0.")
        return

    # Conectar a la base de datos y registrar el préstamo
    conexion = conectar_db()
    if conexion:
        try:
            with conexion.cursor() as cursor:
                sql = """
                INSERT INTO Prestamo (libroID, usuarioID, fechaPrestamo, fechaLimite, cantidadLibros)
                VALUES (%s, %s, %s, %s, %s)
                """
                cursor.execute(sql, (libroID, usuarioID, fechaPrestamo, fechaLimite, cantidadLibros))
                conexion.commit()
                messagebox.showinfo("Éxito", "Préstamo registrado correctamente.\n"
                                             f"Fecha de devolución: {fechaLimite}")
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Error al registrar préstamo: {err}")
        finally:
            conexion.close()


def validar_fecha(fecha_str):
    try:
        datetime.strptime(fecha_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def crear_pestaña_libros(notebook):
    tab_libros = ttk.Frame(notebook)
    notebook.add(tab_libros, text="Mostrar Libros")
    treeview_libros = ttk.Treeview(tab_libros, height=20)
    treeview_libros.pack(fill="both", expand=True)
    ttk.Button(tab_libros, text="Cargar Libros", command=lambda: mostrar_libros(treeview_libros)).pack(pady=10)

def crear_pestaña_usuarios(notebook):
    tab_usuarios = ttk.Frame(notebook)
    notebook.add(tab_usuarios, text="Mostrar Usuarios")
    treeview_usuarios = ttk.Treeview(tab_usuarios, height=20)
    treeview_usuarios.pack(fill="both", expand=True)
    ttk.Button(tab_usuarios, text="Cargar Usuarios", command=lambda: mostrar_usuarios(treeview_usuarios)).pack(pady=10)

def crear_pestaña_insertar_usuario(notebook):
    tab_agregar_usuario = ttk.Frame(notebook)
    notebook.add(tab_agregar_usuario, text="Insertar Usuario")
    etiquetas = ["Nombre:", "Apellido:", "Correo:"]
    entradas = []
    
    for i, texto in enumerate(etiquetas):
        tk.Label(tab_agregar_usuario, text=texto).grid(row=i, column=0, padx=5, pady=5)
        entrada = tk.Entry(tab_agregar_usuario)
        entrada.grid(row=i, column=1, padx=5, pady=5)
        entradas.append(entrada)
    
    ttk.Button(tab_agregar_usuario, text="Agregar Usuario", 
               command=lambda: insertar_usuario(*[entrada.get() for entrada in entradas])).grid(row=len(etiquetas), column=0, columnspan=2, pady=10)

def crear_pestaña_prestamos(notebook):
    tab_prestamos = ttk.Frame(notebook)
    notebook.add(tab_prestamos, text="Mostrar Préstamos")
    columnas = ("Libro ID", "Título", "Usuario ID", "Nombre", "Fecha Préstamo", "Fecha Devolución", "Fecha Límite", "Cantidad")
    
    treeview_prestamos = ttk.Treeview(tab_prestamos, height=20, columns=columnas)
    for col in columnas:
        treeview_prestamos.heading(col, text=col, anchor="center")
        treeview_prestamos.column(col, anchor="center", width=100)
    treeview_prestamos.pack(fill="both", expand=True)

    ttk.Button(tab_prestamos, text="Cargar Préstamos", command=lambda: mostrar_prestamos(treeview_prestamos)).pack(pady=10)

def crear_interfaz():
    ventana = tk.Tk()
    ventana.title("Sistema de Biblioteca")
    ventana.geometry("800x600")

    notebook = ttk.Notebook(ventana)
    notebook.pack(expand=1, fill="both")

    crear_pestaña_libros(notebook)
    crear_pestaña_usuarios(notebook)
    crear_pestaña_insertar_usuario(notebook)
    crear_pestaña_prestamos(notebook)

    ventana.mainloop()

# Ejecutar la interfaz gráfica
if __name__ == "__main__":
    crear_interfaz()