"""
POO II - Unidad 3 - Tema 3.1 Proveedores de datos basados en SQL
Ejemplo 4: conexión a Microsoft SQL Server con pyodbc.

Instalar el conector:   pip install pyodbc
Además necesita el controlador ODBC de Microsoft:
"ODBC Driver 18 for SQL Server" (en Windows suele venir con SQL Server Management Studio;
si no, se descarga de Microsoft).
Necesita SQL Server encendido (SQL Server Express/Developer o Docker).
Puerto por defecto: 1433.
"""
import pyodbc

CADENA = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=localhost,1433;"          # o localhost\\SQLEXPRESS en una instalación Express
    "DATABASE=cooperativa;"
    "UID=poo2;"
    "PWD=Poo2clave!;"                 # SQL Server exige contraseñas fuertes
    "TrustServerCertificate=yes;"     # para pruebas locales sin certificado
)
# Con el usuario de Windows, cambie UID y PWD por:  Trusted_Connection=yes;


def main():
    conexion = None
    try:
        # 1. Conectar
        conexion = pyodbc.connect(CADENA, timeout=5)
        print("Conectado a SQL Server")

        # 2. Probar la conexión
        cursor = conexion.cursor()
        cursor.execute("SELECT @@VERSION")
        print("Versión del servidor:", cursor.fetchone()[0].splitlines()[0])
        cursor.close()

    except pyodbc.Error as error:
        print("No se pudo conectar:", error)

    finally:
        # 3. Cerrar
        if conexion is not None:
            conexion.close()
            print("Conexión cerrada")


if __name__ == "__main__":
    main()
