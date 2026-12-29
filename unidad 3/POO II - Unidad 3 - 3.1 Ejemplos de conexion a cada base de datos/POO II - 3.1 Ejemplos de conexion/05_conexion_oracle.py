"""
POO II - Unidad 3 - Tema 3.1 Proveedores de datos basados en SQL
Ejemplo 5: conexión a Oracle Database con python-oracledb.

Instalar el conector:   pip install oracledb
oracledb trabaja por defecto en modo "Thin": se conecta directo a la base
y NO necesita instalar Oracle Client.

Necesita Oracle encendido. Para clase se usa Oracle Database Free
(gratuita; instalador o contenedor, ver 00_LEEME.txt).
Puerto por defecto: 1521.  Servicio de la base de Oracle Free: FREEPDB1
(en Oracle XE 21c el servicio se llama XEPDB1).
"""
import oracledb

USUARIO = "poo2"
CLAVE = "poo2clave"
DSN = "localhost:1521/FREEPDB1"     # equipo:puerto/servicio  (Easy Connect)


def main():
    conexion = None
    try:
        # 1. Conectar
        conexion = oracledb.connect(user=USUARIO, password=CLAVE, dsn=DSN)
        print("Conectado a Oracle en", DSN)
        print("Versión del servidor:", conexion.version)

        # 2. Probar la conexión. En Oracle todo SELECT necesita FROM:
        #    para consultas sin tabla se usa la tabla especial DUAL.
        cursor = conexion.cursor()
        cursor.execute("SELECT USER, SYSDATE FROM DUAL")
        usuario, fecha = cursor.fetchone()
        print("Usuario conectado:", usuario, "- fecha del servidor:", fecha)
        cursor.close()

    except oracledb.Error as error:
        print("No se pudo conectar:", error)

    finally:
        # 3. Cerrar
        if conexion is not None:
            conexion.close()
            print("Conexión cerrada")


if __name__ == "__main__":
    main()
