from modelos.Producto import Producto

class Bebida(Producto):

    def __init__(self, nombre, precio, cantidad, disponible, volumen):
        super().__init__(nombre, precio, cantidad, disponible)
        self.volumen = volumen

    def mostrar_informacion(self):
        estado = "Sí" if self.disponible else "No"

        print("=================== BEBIDA ===================")
        print(f"Nombre: {self.nombre}")
        print(f"Precio: ${self.obtener_precio():.2f}")
        print(f"Cantidad: {self.cantidad}")
        print(f"Disponible: {estado}")
        print(f"Volumen: {self.volumen} ml")