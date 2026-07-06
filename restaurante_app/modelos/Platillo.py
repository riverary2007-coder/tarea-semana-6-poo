from modelos.Producto import Producto

class Platillo(Producto):

    def __init__(self, nombre, precio, cantidad, disponible, calorias):
        super().__init__(nombre, precio, cantidad, disponible)
        self.calorias = calorias

    def mostrar_informacion(self):
        estado = "Sí" if self.disponible else "No"

        print("================== PLATILLO ==================")
        print(f"Nombre: {self.nombre}")
        print(f"Precio: ${self.obtener_precio():.2f}")
        print(f"Cantidad: {self.cantidad}")
        print(f"Disponible: {estado}")
        print(f"Calorías: {self.calorias}")