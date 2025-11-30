from modelos import Cliente, Pedido
from logica_envios import construir_grafo
import sqlite3
import time



grafo = construir_grafo()

def crear_pedido():
    conn = sqlite3.connect("zara.db")
    cursor = conn.cursor()

    # Seleccionar cliente ficticio
    cliente = Cliente(1, "Cliente Demo")

    # Mostrar tiendas
    cursor.execute("SELECT id, nombre FROM tiendas")
    tiendas = cursor.fetchall()

    print("Tiendas disponibles:")
    for t in tiendas:
        print(f"{t[0]}. {t[1]}")

    tienda_id = int(input("Selecciona la tienda destino: "))
    tienda_dest = f"T{tienda_id}"

    # Elegir un almacén (simple: el primero)
    cursor.execute("SELECT id FROM almacenes LIMIT 1")
    almacen_id = cursor.fetchone()[0]
    almacen_origen = f"A{almacen_id}"

    pedido = Pedido(1, cliente, tienda_dest)

    # Calcular ruta óptima
    ruta = grafo.dijkstra(almacen_origen, tienda_dest)
    pedido.ruta = ruta

    print("\nRuta óptima calculada:")
    for paso in ruta:
        print(" ->", paso)

    conn.close()
def simular_tracking(pedido):
    print("\n--- TRACKING DEL PEDIDO ---")

    estados = [
        "Pendiente",
        "Enviado desde almacén",
        "En camino",
        "Llegando a tienda destino",
        "Entregado"
    ]

    for estado in estados:
        pedido.actualizar_estado(estado)
        time.sleep(1)
from modelos import Pedido
from logica_envios import construir_grafo
import time

def simular_tracking(pedido):
    print("\n--- TRACKING DEL PEDIDO ---\n")

    estados = [
        "Pendiente",
        "Enviado desde almacén",
        "En camino",
        "Llegando a tienda destino",
        "Entregado"
    ]

    for estado in estados:
        pedido.actualizar_estado(estado)
        time.sleep(1)


def crear_pedido():
    print("\n--- CREAR PEDIDO ---")
    cliente = input("Nombre del cliente: ")

    tienda_destino = input("ID de la tienda destino (ej: T3): ")
    almacen_origen = input("ID del almacén origen (ej: A1): ")

    # Crear pedido
    pedido = Pedido(cliente, tienda_destino)

    # Obtener grafo
    grafo = construir_grafo()

    # Calcular ruta
    ruta, distancia = grafo.dijkstra(almacen_origen, tienda_destino)

    print("\nRuta óptima calculada:")
    print(" -> ".join(ruta))
    print(f"Distancia total: {distancia/1000:.2f} km")

    # Tracking visual
    simular_tracking(pedido)
