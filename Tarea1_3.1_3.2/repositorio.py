import mysql.connector
from mysql.connector import Error

CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "Pancho22.",  
    "database": "paquetes_db",
    "port": 3306,
}


def conectar():
    return mysql.connector.connect(**CONFIG)


def ejecutar(sql, parametros=(), fetch=False):
    conexion = None
    cursor = None
    try:
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute(sql, parametros)
        if fetch:
            return cursor.fetchall()
        conexion.commit()
        return cursor.lastrowid
    finally:
        if cursor is not None:
            cursor.close()
        if conexion is not None and conexion.is_connected():
            conexion.close()


if __name__ == "__main__":
    print("=== Paquetes registrados en MySQL ===")
    filas = ejecutar("SELECT codigo, destino, precio, cupos FROM paquetes;", fetch=True)
    for fila in filas:
        print(fila)

    print("\n=== Prueba de consulta parametrizada (dato válido) ===")
    nuevo_id = ejecutar(
        "INSERT INTO paquetes (destino, precio, cupos) VALUES (%s, %s, %s);",
        ("Loja - Vilcabamba", 140.00, 12),
    )
    print(f"Paquete insertado con código: {nuevo_id}")

    print("\n=== Prueba de dato inválido (debe ser rechazado por CHECK) ===")
    try:
        ejecutar(
            "INSERT INTO paquetes (destino, precio, cupos) VALUES (%s, %s, %s);",
            ("Destino inválido", -50.00, 10),
        )
    except Error as e:
        print(f"Rechazado correctamente por MySQL: {e}")

    print("\n=== Prueba de llave foránea inválida ===")
    try:
        ejecutar(
            "INSERT INTO reservas (id_cliente, codigo_paquete, cantidad, fecha) VALUES (%s, %s, %s, %s);",
            (999, 1, 2, "2026-12-27"),
        )
    except Error as e:
        print(f"Rechazado correctamente por FOREIGN KEY: {e}")
