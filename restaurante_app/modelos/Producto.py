class Producto:

    def __init__(self, nombre: str, precio: float, cantidad: int, disponible: bool):
        self.nombre = nombre
        self.__precio = precio
        self.cantidad = cantidad
        self.disponible = disponible

    def obtener_precio(self):
        return self.__precio

    def cambiar_precio(self, nuevo_precio):
        if nuevo_precio > 0:
            self.__precio = nuevo_precio
        else:
            print("El precio debe ser mayor que cero.")

    def mostrar_informacion(self):
        estado = "Sí" if self.disponible else "No"

        print("================== PRODUCTO ==================")
        print(f"Nombre: {self.nombre}")
        print(f"Precio: ${self.__precio:.2f}")
        print(f"Cantidad: {self.cantidad}")
        print(f"Disponible: {estado}")

    def __str__(self):
        estado = "Sí" if self.disponible else "No"

        return (f"Producto: {self.nombre} | "
                f"Precio: ${self.__precio:.2f} | "
                f"Cantidad: {self.cantidad} | "
                f"Disponible: {estado}")