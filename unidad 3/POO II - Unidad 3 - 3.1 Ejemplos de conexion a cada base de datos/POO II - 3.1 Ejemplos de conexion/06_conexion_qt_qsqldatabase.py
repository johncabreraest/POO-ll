"""
POO II - Unidad 3 - Tema 3.1 y 3.2
Ejemplo 6: la misma conexión, pero con PyQt6 (QSqlDatabase).

Es la forma que usamos en el proyecto de la cooperativa.
Cambie MOTOR para probar otro proveedor. Qt usa un driver por motor:
  QSQLITE  SQLite       (viene listo con PyQt6)
  QMYSQL   MySQL/MariaDB
  QPSQL    PostgreSQL
  QODBC    SQL Server (por ODBC)
  QOCI     Oracle
Que el driver aparezca en la lista no basta: QMYSQL, QPSQL y QOCI necesitan
además las librerías cliente del motor instaladas en el equipo (por ejemplo
libmysql.dll, libpq.dll u Oracle Instant Client). Si falla, el mensaje lo dice.
Para Oracle desde PyQt es más simple usar oracledb (ejemplo 5).
"""
import sys
from PyQt6.QtCore import QCoreApplication
from PyQt6.QtSql import QSqlDatabase, QSqlQuery

MOTOR = "QSQLITE"      # QSQLITE, QMYSQL, QPSQL, QODBC o QOCI

CONFIG = {
    "QSQLITE": {"base": "cooperativa.db", "prueba": "SELECT sqlite_version()"},
    "QMYSQL":  {"host": "localhost", "puerto": 3306, "base": "cooperativa",
                "usuario": "poo2", "clave": "poo2clave", "prueba": "SELECT VERSION()"},
    "QPSQL":   {"host": "localhost", "puerto": 5432, "base": "cooperativa",
                "usuario": "poo2", "clave": "poo2clave", "prueba": "SELECT version()"},
    "QODBC":   {"base": "DRIVER={ODBC Driver 18 for SQL Server};SERVER=localhost,1433;"
                        "DATABASE=cooperativa;UID=poo2;PWD=Poo2clave!;TrustServerCertificate=yes;",
                "prueba": "SELECT @@VERSION"},
    "QOCI":    {"host": "localhost", "puerto": 1521, "base": "FREEPDB1",
                "usuario": "poo2", "clave": "poo2clave", "prueba": "SELECT USER FROM DUAL"},
}


def main():
    app = QCoreApplication(sys.argv)          # Qt necesita una aplicación creada
    print("Drivers disponibles en este equipo:", QSqlDatabase.drivers())

    c = CONFIG[MOTOR]
    # 1. Elegir el driver y poner los datos de conexión
    bd = QSqlDatabase.addDatabase(MOTOR)
    bd.setDatabaseName(c["base"])
    if "host" in c:
        bd.setHostName(c["host"])
        bd.setPort(c["puerto"])
        bd.setUserName(c["usuario"])
        bd.setPassword(c["clave"])

    # 2. Abrir y probar
    if not bd.open():
        print("No se pudo conectar:", bd.lastError().text())
        return
    print("Conectado con", MOTOR)
    consulta = QSqlQuery(bd)
    if consulta.exec(c["prueba"]) and consulta.next():
        print("Respuesta del servidor:", str(consulta.value(0)).splitlines()[0])

    # 3. Cerrar
    consulta.finish()
    bd.close()
    print("Conexión cerrada")


if __name__ == "__main__":
    main()
