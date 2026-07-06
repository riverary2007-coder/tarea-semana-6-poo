from modelos.Platillo import Platillo
from modelos.Bebida import Bebida
from servicios.Restaurante import Restaurante

# Crear el restaurante
restaurante = Restaurante()

# Crear platillos
platillo1 = Platillo("Pizza", 12.50, 10, True, 850)
platillo2 = Platillo("Hamburguesa", 8.50, 15, True, 700)

# Crear bebidas
bebida1 = Bebida("Coca-Cola", 2.00, 30, True, 500)
bebida2 = Bebida("Jugo de Naranja", 3.00, 20, False, 350)

# Agregar productos
restaurante.agregar_producto(platillo1)
restaurante.agregar_producto(platillo2)
restaurante.agregar_producto(bebida1)
restaurante.agregar_producto(bebida2)

# Mostrar productos
restaurante.mostrar_productos()