import sqlite3

def crear_bd():
    conn = sqlite3.connect("zara.db")
    cursor = conn.cursor()

    # Crear tablas
    cursor.execute("DROP TABLE IF EXISTS almacenes")
    cursor.execute("DROP TABLE IF EXISTS tiendas")

    cursor.execute("""
        CREATE TABLE almacenes(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT,
            direccion TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE tiendas(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT,
            direccion TEXT
        )
    """)

    # Insertar almacenes de ejemplo
    cursor.executemany("""
        INSERT INTO almacenes(nombre, direccion)
        VALUES (?, ?)
    """, [
        ("Almacén Central Norte", "Madrid Norte"),
        ("Almacén Sur", "Madrid Sur")
    ])

    # Insertar tiendas de ejemplo
    cursor.executemany("""
        INSERT INTO tiendas(nombre, direccion)
        VALUES (?, ?)
    """, [
        ("ZARA Sol", "Puerta del Sol"),
        ("ZARA Goya", "Calle Goya"),
        ("ZARA La Vaguada", "Centro Comercial La Vaguada"),
    ])

    conn.commit()
    conn.close()
    print("Base de datos creada correctamente.")

if __name__ == "__main__":
    crear_bd()
