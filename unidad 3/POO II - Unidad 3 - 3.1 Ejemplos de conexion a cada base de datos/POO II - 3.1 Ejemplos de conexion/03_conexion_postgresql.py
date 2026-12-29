"""
POO II - Unidad 3 - Tema 3.1 Proveedores de datos basados en SQL
Ejemplo 3: conexión a PostgreSQL con psycopg (versión 3).

Instalar el conector:   pip install "psycopg[binary]"
Necesita PostgreSQL encendido (instalador de postgresql.org o Docker)
y una base y un usuario creados (ver 00_LEEME.txt).
Puerto por defecto: 5432.
"""
import psycopg

DATOS = {
    "host": "localhost",
    "port": 5432,
    "user": "poo2",
    "password": "poo2clave",
    "dbname": "cooperativa",     # en PostgreSQL se llama dbname
}


def main():
    try:
        # 1. Conectar (el with cierra la conexión al terminar)
        with psycopg.connect(**DATOS) as conexion:
            print("Conectado a PostgreSQL en", DATOS["host"], "- base:", DATOS["dbname"])

            # 2. Probar la conexión
            with conexion.cursor() as cursor:
                cursor.execute("SELECT version()")
                print("Versión del servidor:", cursor.fetchone()[0])

        # 3. Al salir del with la conexión ya está cerrada
        print("Conexión cerrada")

    except psycopg.Error as error:
        print("No se pudo conectar:", error)


if __name__ == "__main__":
    main()
