import mysql.connector

CONFIG = {
    "host": "localhost",
    "port": 3306,
    "user": "root",
    "password": "Pancho22.",
}

def main():
    conexion = None
    try:
        # 1. Conectar al servidor MySQL
        conexion = mysql.connector.connect(**CONFIG)
        cursor = conexion.cursor()
        print("Conectado a MySQL")

        # 2. Versión del motor
        cursor.execute("SELECT VERSION()")
        print("Versión del motor:", cursor.fetchone()[0])

        # 3. Crear la base de datos si no existe y usarla
        cursor.execute("CREATE DATABASE IF NOT EXISTS cooperativa")
        cursor.execute("USE cooperativa")

        # 4. Crear la tabla usuarios
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS usuarios (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nombre VARCHAR(100) NOT NULL,
                apellido VARCHAR(100) NOT NULL,
                correo VARCHAR(150) UNIQUE NOT NULL,
                direccion VARCHAR(200) NOT NULL,
                edad INT NOT NULL
            )
        """)

        # 5. Insertar los 5 registros
        usuarios = [
            ("Ana", "Pérez", "ana.perez@mail.com", "Av. Solano 120", 22),
            ("Luis", "Mora", "luis.mora@mail.com", "Calle Larga 45", 25),
            ("Rosa", "Quito", "rosa.quito@mail.com", "Av. Ordóñez Lasso 300", 21),
            ("Carlos", "Vega", "carlos.vega@mail.com", "Remigio Crespo 88", 28),
            ("María", "León", "maria.leon@mail.com", "Av. de las Américas 512", 24),
        ]
        cursor.executemany(
            """
            INSERT IGNORE INTO usuarios (nombre, apellido, correo, direccion, edad)
            VALUES (%s, %s, %s, %s, %s)
            """,
            usuarios,
        )
        conexion.commit()
        print("Registros insertados/verificados correctamente\n")

        # 6. Mostrar los datos
        cursor.execute("SELECT * FROM usuarios")
        for fila in cursor.fetchall():
            print(fila)

        cursor.close()

    except mysql.connector.Error as error:
        print("No se pudo conectar:", error)

    finally:
        if conexion is not None and conexion.is_connected():
            conexion.close()
            print("\nConexión cerrada")

if __name__ == "__main__":
    main()
