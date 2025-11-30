from crear_bd import crear_bd
from simulador_pedidos import crear_pedido
import sqlite3
from logica_envios import construir_grafo


def ver_almacenes():
    conn = sqlite3.connect("zara.db")
    cursor = conn.cursor()
    cursor.execute("SELECT id, nombre, direccion FROM almacenes")
    for a in cursor.fetchall():
        print(a)
    conn.close()

def ver_tiendas():
    conn = sqlite3.connect("zara.db")
    cursor = conn.cursor()
    cursor.execute("SELECT id, nombre, direccion FROM tiendas")
    for t in cursor.fetchall():
        print(t)
    conn.close()


grafo_global = construir_grafo()

def main():
    crear_bd()  # Se recrea para tener datos frescos

    while True:
        print("\n=== ZARA LOGISTICS MADRID ===")
        print("1. Ver almacenes")
        print("2. Ver tiendas")
        print("3. Simular pedido online")
        print("4. Visualizar grafo")
        print("5. Salir")


        op = input("Opción: ")

        if op == "1":
            ver_almacenes()
        elif op == "2":
            ver_tiendas()
        elif op == "3":
            crear_pedido()
        if op == "4":
            grafo_global.mostrar_nodos()
            grafo_global.mostrar_aristas()
            grafo_global.dibujar_grafo_consola()
        elif op == "5":
            break
        else:
            print("Opción inválida.")

if __name__ == "__main__":
    main()
