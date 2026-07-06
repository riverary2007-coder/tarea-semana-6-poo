from modelos.Producto import Producto
from modelos.Cliente import Cliente

class Restaurante:

    def __init__(self):
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto: Producto):
        self.productos.append(producto)

    def agregar_cliente(self, cliente: Cliente):
        self.clientes.append(cliente)

    def mostrar_productos(self):
        print("\n========== PRODUCTOS REGISTRADOS ==========\n")

        for producto in self.productos:
            producto.mostrar_informacion()
            print("------------------------------------------")

    def mostrar_clientes(self):
        print("\n========== CLIENTES REGISTRADOS ==========\n")

        for cliente in self.clientes:
            print(cliente)