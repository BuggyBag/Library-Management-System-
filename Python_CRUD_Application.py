import mysql.connector
import os
from datetime import datetime

# Configuración de conexión a la base de datos
def conectar_db():
    try:
        return mysql.connector.connect(
            host="localhost",
            user=os.getenv("DB_USER", "root"),  # Puedes establecer las credenciales como variables de entorno
            password=os.getenv("DB_PASS", "MySQL0159_"),
            database="biblioteca"
        )
    except mysql.connector.Error as err:
        print(f"Error al conectar a la base de datos: {err}")
        return None

# Validar si la fecha tiene el formato correcto
def validar_fecha(fecha_str):
    try:
        datetime.strptime(fecha_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False

# Mostrar todos los libros disponibles
def mostrar_libros():
    conexion = conectar_db()
    if conexion:
        try:
            with conexion.cursor() as cursor:
                cursor.execute("SELECT * FROM Libro")
                libros = cursor.fetchall()
                print("Libros disponibles:")
                for libro in libros:
                    print(libro)
        except mysql.connector.Error as err:
            print(f"Error al consultar libros: {err}")
        finally:
            conexion.close()
    else:
        print("No se pudo establecer conexión con la base de datos.")

# Mostrar todos los usuarios registrados
def mostrar_usuarios():
    conexion = conectar_db()
    if conexion:
        try:
            with conexion.cursor() as cursor:
                cursor.execute("SELECT * FROM Usuario")
                usuarios = cursor.fetchall()
                print("Usuarios registrados:")
                for usuario in usuarios:
                    print(usuario)
        except mysql.connector.Error as err:
            print(f"Error al consultar usuarios: {err}")
        finally:
            conexion.close()
    else:
        print("No se pudo establecer conexión con la base de datos.")

# Insertar un nuevo usuario
def insertar_usuario(nombre, apellido, correo):
    conexion = conectar_db()
    if conexion:
        try:
            with conexion.cursor() as cursor:
                sql = "INSERT INTO Usuario (nombre, apellido, correo) VALUES (%s, %s, %s)"
                valores = (nombre, apellido, correo)
                cursor.execute(sql, valores)
                conexion.commit()
                print("Usuario insertado correctamente.")
        except mysql.connector.Error as err:
            print(f"Error al insertar usuario: {err}")
        finally:
            conexion.close()
    else:
        print("No se pudo establecer conexión con la base de datos.")

# Registrar un préstamo
def registrar_prestamo(libroID, usuarioID, fechaPrestamo, fechaLimite, cantidadLibros):
    if cantidadLibros <= 0:
        print("La cantidad de libros debe ser mayor a 0.")
        return

    if not validar_fecha(fechaPrestamo) or not validar_fecha(fechaLimite):
        print("Las fechas deben estar en el formato 'YYYY-MM-DD'.")
        return

    conexion = conectar_db()
    if conexion:
        try:
            with conexion.cursor() as cursor:
                sql = """
                INSERT INTO Prestamo (libroID, usuarioID, fechaPrestamo, fechaLimite, cantidadLibros)
                VALUES (%s, %s, %s, %s, %s)
                """
                valores = (libroID, usuarioID, fechaPrestamo, fechaLimite, cantidadLibros)
                cursor.execute(sql, valores)
                conexion.commit()
                print("Préstamo registrado correctamente.")
        except mysql.connector.Error as err:
            print(f"Error al registrar préstamo: {err}")
        finally:
            conexion.close()
    else:
        print("No se pudo establecer conexión con la base de datos.")

# Función para mostrar préstamos vigentes por usuario
def mostrar_prestamos_por_usuario(usuarioID):
    conexion = conectar_db()
    if conexion:
        try:
            with conexion.cursor() as cursor:
                sql = """
                SELECT p.libroID, l.titulo, p.fechaPrestamo, p.fechaDevolucion, p.fechaLimite, p.cantidadLibros
                FROM Prestamo p
                JOIN Libro l ON p.libroID = l.libroID
                WHERE p.usuarioID = %s AND p.fechaDevolucion IS NULL
                """
                cursor.execute(sql, (usuarioID,))
                prestamos = cursor.fetchall()
                if prestamos:
                    print(f"Préstamos vigentes para el usuario ID {usuarioID}:")
                    for prestamo in prestamos:
                        print(prestamo)
                else:
                    print(f"No hay préstamos vigentes para el usuario ID {usuarioID}.")
        except mysql.connector.Error as err:
            print(f"Error al consultar los préstamos: {err}")
        finally:
            conexion.close()
    else:
        print("No se pudo establecer conexión con la base de datos.")

# Función para mostrar préstamos vigentes por fecha
def mostrar_prestamos_por_fecha(year, month, day):
    fecha = f"{year}-{month:02d}-{day:02d}"
    if not validar_fecha(fecha):
        print("Fecha inválida.")
        return

    conexion = conectar_db()
    if conexion:
        try:
            with conexion.cursor() as cursor:
                sql = """
                SELECT p.libroID, l.titulo, p.fechaPrestamo, p.fechaDevolucion, p.fechaLimite, p.cantidadLibros
                FROM Prestamo p
                JOIN Libro l ON p.libroID = l.libroID
                WHERE p.fechaLimite >= %s AND p.fechaDevolucion IS NULL
                """
                cursor.execute(sql, (fecha,))
                prestamos = cursor.fetchall()
                if prestamos:
                    print(f"Préstamos vigentes a partir de la fecha {fecha}:")
                    for prestamo in prestamos:
                        print(prestamo)
                else:
                    print(f"No hay préstamos vigentes a partir de la fecha {fecha}.")
        except mysql.connector.Error as err:
            print(f"Error al consultar los préstamos: {err}")
        finally:
            conexion.close()
    else:
        print("No se pudo establecer conexión con la base de datos.")

# Función para mostrar préstamos vigentes por libro (según autor, título, usuario o fecha)
def mostrar_prestamos_por_libro():
    conexion = conectar_db()
    if conexion:
        try:
            print("¿Por qué deseas buscar los préstamos vigentes?")
            print("1. Buscar por autor")
            print("2. Buscar por título")
            print("3. Buscar por usuario")
            print("4. Buscar por fecha")
            print("5. Mostrar todos los préstamos vigentes")
            buscar_tipo = input("Selecciona una opción (1, 2, 3, 4, 5): ").strip()

            # Crear la consulta base
            sql = """
            SELECT p.libroID, l.titulo, p.fechaPrestamo, p.fechaDevolucion, p.fechaLimite, p.cantidadLibros, l.autor, u.nombre, u.apellido
            FROM Prestamo p
            JOIN Libro l ON p.libroID = l.libroID
            JOIN Usuario u ON p.usuarioID = u.usuarioID
            WHERE p.fechaDevolucion IS NULL
            """

            parametros = []

            # Según la opción seleccionada, construimos la consulta con la condición adecuada
            if buscar_tipo == "1":  # Buscar por autor
                autor = input("Autor: ").strip()
                sql += " AND l.autor LIKE %s"
                parametros.append('%' + autor + '%')
            elif buscar_tipo == "2":  # Buscar por título
                titulo = input("Título: ").strip()
                sql += " AND l.titulo LIKE %s"
                parametros.append('%' + titulo + '%')
            elif buscar_tipo == "3":  # Buscar por usuario
                usuarioID = int(input("ID del usuario: ").strip())
                sql += " AND p.usuarioID = %s"
                parametros.append(usuarioID)
            elif buscar_tipo == "4":  # Buscar por fecha
                year = int(input("Año: "))
                month = int(input("Mes: "))
                day = int(input("Día: "))
                sql += " AND p.fechaPrestamo = %s"
                parametros.append(f"{year}-{month:02d}-{day:02d}")
            elif buscar_tipo == "5":  # Mostrar todos los préstamos
                pass  # No añadimos ninguna condición adicional
            else:
                print("Opción no válida.")
                return

            # Ejecutar la consulta
            with conexion.cursor() as cursor:
                cursor.execute(sql, tuple(parametros))
                prestamos = cursor.fetchall()

                if prestamos:
                    print("Préstamos vigentes por libro:")
                    for prestamo in prestamos:
                        print(prestamo)
                else:
                    print("No hay préstamos vigentes para esa búsqueda.")
        except mysql.connector.Error as err:
            print(f"Error al consultar los préstamos: {err}")
        finally:
            conexion.close()
    else:
        print("No se pudo establecer conexión con la base de datos.")

# Menú de opciones
def menu():
    while True:
        print("\nMenú de opciones:")
        print("1. Mostrar libros")
        print("2. Mostrar usuarios")
        print("3. Insertar nuevo usuario")
        print("4. Registrar préstamo")
        print("5. Mostrar préstamos vigentes por libro")
        print("6. Salir")
        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            mostrar_libros()
        elif opcion == "2": 
            mostrar_usuarios()
        elif opcion == "3":
            nombre = input("Nombre: ").strip()
            apellido = input("Apellido: ").strip()
            correo = input("Correo: ").strip()
            insertar_usuario(nombre, apellido, correo)
        elif opcion == "4":
            try:
                libroID = int(input("ID del libro: "))
                usuarioID = int(input("ID del usuario: "))
                fechaPrestamo = input("Fecha de préstamo (YYYY-MM-DD): ").strip()
                fechaLimite = input("Fecha límite (YYYY-MM-DD): ").strip()
                cantidadLibros = int(input("Cantidad de libros: "))
                registrar_prestamo(libroID, usuarioID, fechaPrestamo, fechaLimite, cantidadLibros)
            except ValueError:
                print("Los IDs y la cantidad de libros deben ser números enteros.")
        elif opcion == "5":
            mostrar_prestamos_por_libro()  # Llamar directamente a la función para mostrar los préstamos
        elif opcion == "6":
            print("Saliendo...")
            break
        else:
            print("Opción inválida. Por favor selecciona una opción válida.")

# Ejecutar el menú
if __name__ == "__main__":
    menu()
