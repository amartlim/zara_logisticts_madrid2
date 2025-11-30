class Almacen:
    def __init__(self, id, nombre, direccion):
        self.id = id
        self.nombre = nombre
        self.direccion = direccion

    def __str__(self):
        return f"[Almacén {self.id}] {self.nombre} - {self.direccion}"


class Tienda:
    def __init__(self, id, nombre, direccion):
        self.id = id
        self.nombre = nombre
        self.direccion = direccion

    def __str__(self):
        return f"[Tienda {self.id}] {self.nombre} - {self.direccion}"


class Cliente:
    def __init__(self, id, nombre):
        self.id = id
        self.nombre = nombre


class Pedido:
    def __init__(self, id, cliente, tienda_destino):
        self.id = id
        self.cliente = cliente
        self.tienda_destino = tienda_destino
        self.ruta = None
        self.estado = "Pendiente"

    def actualizar_estado(self, nuevo_estado):
        self.estado = nuevo_estado
        print(f"[Estado] El pedido ahora está: {self.estado}")
def actualizar_estado(self, nuevo_estado):
    self.estado = nuevo_estado
    print(f"Estado del pedido actualizado: {nuevo_estado}")

