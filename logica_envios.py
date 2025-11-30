import heapq
import sqlite3
from modelos import Almacen, Tienda

class Graph:
    def mostrar_nodos(self):
        print("\n--- NODOS DEL GRAFO ---")
        for nodo in self.nodos:
            tipo = "Almacén" if nodo.startswith("A") else "Tienda"
            print(f"{nodo}  ({tipo})")

    def mostrar_aristas(self):
        print("\n--- CONEXIONES (ARISTAS) ---")
        for origen in self.aristas:
            for destino, distancia in self.aristas[origen]:
                print(f"{origen} -> {destino}   {distancia}m")

    def dibujar_grafo_consola(self):
        print("\n=== MAPA SIMPLIFICADO DE ZARA LOGISTICS ===\n")

        for nodo in self.nodos:
            conexiones = ", ".join(
                f"{destino}({dist}m)" for destino, dist in self.aristas[nodo]
            )
            print(f"{nodo}: {conexiones}")
    def mostrar_ruta(self, ruta):
        print("\n=== RUTA ÓPTIMA ===")
        for i, nodo in enumerate(ruta):
            if i < len(ruta) - 1:
                print(f"{nodo}  -->  {ruta[i+1]}")
            else:
                print(f"{nodo}")


    def __init__(self):
        self.nodos = {}
        self.aristas = {}

    def add_node(self, node_id):
        self.nodos[node_id] = True
        self.aristas[node_id] = []

    def add_edge(self, origen, destino, distancia):
        self.aristas[origen].append((destino, distancia))
        self.aristas[destino].append((origen, distancia))

    def dijkstra(self, inicio, fin):
        distancias = {n: float("inf") for n in self.nodos}
        distancias[inicio] = 0
        anterior = {}
        cola = [(0, inicio)]

        while cola:
            distancia_actual, nodo_actual = heapq.heappop(cola)

            if nodo_actual == fin:
                break

            for vecino, peso in self.aristas[nodo_actual]:
                nueva_dist = distancia_actual + peso

                if nueva_dist < distancias[vecino]:
                    distancias[vecino] = nueva_dist
                    anterior[vecino] = nodo_actual
                    heapq.heappush(cola, (nueva_dist, vecino))

        # Reconstruir ruta
        ruta = []
        actual = fin
        while actual in anterior:
            ruta.append(actual)
            actual = anterior[actual]
        ruta.append(inicio)
        ruta.reverse()

        return ruta

def construir_grafo():
    conn = sqlite3.connect("zara.db")
    cursor = conn.cursor()

    grafo = Graph()

    # Cargar almacenes y tiendas
    cursor.execute("SELECT id FROM almacenes")
    for (id,) in cursor.fetchall():
        grafo.add_node(f"A{id}")

    cursor.execute("SELECT id FROM tiendas")
    for (id,) in cursor.fetchall():
        grafo.add_node(f"T{id}")

    # Conexiones ficticias entre todos los nodos (300m–5km)
    import random
    ids = list(grafo.nodos.keys())

    for i in range(len(ids)):
        for j in range(i + 1, len(ids)):
            grafo.add_edge(ids[i], ids[j], random.randint(300, 5000))

    return grafo
