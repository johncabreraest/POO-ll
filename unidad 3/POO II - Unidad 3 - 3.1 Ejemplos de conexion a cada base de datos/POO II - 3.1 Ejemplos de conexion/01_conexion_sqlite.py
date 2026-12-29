"""
POO II - Unidad 3 - Tema 3.1 Proveedores de datos basados en SQL
Ejemplo 1: conexión a SQLite con el módulo sqlite3 (viene con Python).

SQLite no es un servidor: la base es un archivo .db.
No hay usuario, contraseña ni puerto. No necesita instalar nada.
Ejecutar:  python 01_conexion_sqlite.py
"""
import sqlite3

ARCHIVO_BD = "cooperativa.db"      # si no existe, SQLite lo crea


def main():
    conexion = None
    try:
        # 1. Conectar (abrir o crear el archivo)
        conexion = sqlite3.connect(ARCHIVO_BD)
        print("Conectado a SQLite, archivo:", ARCHIVO_BD)

        # 2. Probar la conexión con una consulta
        cursor = conexion.cursor()
        cursor.execute("SELECT sqlite_version()")
        print("Versión del motor:", cursor.fetchone()[0])
        cursor.close()
        #CREAR TABLA
        cursor = conexion.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                apellido TEXT NOT NULL,
                correo TEXT UNIQUE NOT NULL,
                direccion TEXT NOT NULL,
                edad INTEGER NOT NULL
            )
        """)
        print("Tabla 'usuarios' creada o ya existía.")
        cursor.close()

    except sqlite3.Error as error:
        print("No se pudo conectar:", error)

    finally:
        # 3. Cerrar siempre la conexión
        if conexion is not None:
            conexion.close()
            print("Conexión cerrada")


if __name__ == "__main__":
    main()
