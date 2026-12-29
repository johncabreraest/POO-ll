"""
POO II - Unidad 3 - Tema 3.1 Proveedores de datos basados en SQL
Ejemplo 2: conexión a MySQL o MariaDB con mysql-connector-python.

Instalar el conector:   pip install mysql-connector-python
Necesita un servidor MySQL/MariaDB encendido (XAMPP, MySQL Installer o Docker)
y una base y un usuario creados (ver 00_LEEME.txt).
Puerto por defecto: 3306.
"""
import mysql.connector
from mysql.connector import Error

DATOS = {
    "host": "localhost",
    "port": 3306,
    "user": "poo2",
    "password": "poo2clave",
    "database": "cooperativa",
}


def main():
    conexion = None
    try:
        # 1. Conectar al servidor
        conexion = mysql.connector.connect(**DATOS)
        print("Conectado a MySQL/MariaDB en", DATOS["host"], "- base:", DATOS["database"])

        # 2. Probar la conexión
        cursor = conexion.cursor()
        cursor.execute("SELECT VERSION()")
        print("Versión del servidor:", cursor.fetchone()[0])
        cursor.close()

    except Error as error:
        print("No se pudo conectar:", error)

    finally:
        # 3. Cerrar
        if conexion is not None and conexion.is_connected():
            conexion.close()
            print("Conexión cerrada")


if __name__ == "__main__":
    main()
