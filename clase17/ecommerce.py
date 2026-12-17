"""
Desarrollar Python para un ecommerce que nos permita:
registrar ventas de diferentes productos (diccionarios con id, precio, cantidad y categoria)
agrupar por categorias
contabilizar unidades totales de cada producto
mostrar los 5 mas vendidos
historial de los últimos 10 productos vendidos
la idea es que practiqueis a usar Counter, defaultdict y deque (en este ejercicio hay oportunidad para los tres)
"""

from collections import Counter, defaultdict, deque
from pprint import pprint


class Ecommerce:

    def __init__(self):
        self.ventas = defaultdict(list)     # crea un diccionario en el que cada categoría contiene una lista de ventas
        self.categoria = Counter()
        self.unidades = Counter()
        self.historial = deque(maxlen=10)

    def registrar_venta(self, producto):

        categoria = producto["categoria"]
        id_producto = producto["id"]
        cantidad = producto["cantidad"]

        """
        Utilizamos .copy() para guardar una copia del diccionario.
        De esta manera, si posteriormente modificamos el diccionario original, no se alterarán los datos de las ventas ya registradas.
        """
        # Agrupar ventas por categoría
        self.ventas[categoria].append(producto.copy())

        # Contabilizar unidades vendidas por caegoria
        self.categoria[categoria] += cantidad      # Sumamos las cantidades con cada venta de cada categoria

        # Contabilizar unidades vendidas
        self.unidades[id_producto] += cantidad      # Sumamos las cantidades con cada venta de un tipo de producto

        # Guardar en el historial
        self.historial.append(producto.copy())      # Vamos guardanado en la cola del historial las ventas

    def mostrar_registro_ventas_categorias(self):
        print("\nVENTAS POR CATEGORÍA")
        pprint(dict(self.ventas))

    def mostrar_ventas_categorias(self):
        print("\nVENTAS POR CATEGORÍA")
        for categoria, cantidad in self.categoria.items():
            print(f"categoria {categoria}: {cantidad} unidades")

    def mostrar_unidades(self):
        print("\nUNIDADES VENDIDAS POR PRODUCTO")

        for producto, cantidad in self.unidades.items():
            print(f"Producto {producto}: {cantidad} unidades")

    def mostrar_top5(self):
        print("\nTOP 5 PRODUCTOS MÁS VENDIDOS")

        for producto, cantidad in self.unidades.most_common(5):
            print(f"Producto {producto}: {cantidad} unidades")

    def mostrar_historial(self):
        print("\nÚLTIMOS 10 PRODUCTOS VENDIDOS")

        for producto in reversed(self.historial):
            pprint(producto)


# PROGRAMA PRINCIPAL

tienda = Ecommerce()

productos = [
    {"id": 1, "precio": 800, "cantidad": 2, "categoria": "Informática"},
    {"id": 2, "precio": 25, "cantidad": 5, "categoria": "Accesorios"},
    {"id": 3, "precio": 300, "cantidad": 3, "categoria": "Telefonía"},
    {"id": 1, "precio": 800, "cantidad": 4, "categoria": "Informática"},
    {"id": 4, "precio": 50, "cantidad": 8, "categoria": "Accesorios"},
    {"id": 5, "precio": 120, "cantidad": 2, "categoria": "Informática"},
    {"id": 2, "precio": 25, "cantidad": 6, "categoria": "Accesorios"},
    {"id": 6, "precio": 600, "cantidad": 1, "categoria": "Telefonía"},
    {"id": 3, "precio": 300, "cantidad": 5, "categoria": "Telefonía"},
    {"id": 7, "precio": 40, "cantidad": 3, "categoria": "Accesorios"},
    {"id": 4, "precio": 50, "cantidad": 4, "categoria": "Accesorios"},
    {"id": 1, "precio": 800, "cantidad": 1, "categoria": "Informática"}
]

for producto in productos:
    tienda.registrar_venta(producto)

tienda.mostrar_registro_ventas_categorias()
tienda.mostrar_ventas_categorias()
tienda.mostrar_unidades()
tienda.mostrar_top5()
tienda.mostrar_historial()