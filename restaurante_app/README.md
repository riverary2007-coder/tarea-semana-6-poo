# Restaurante App 🍽️

## Autor
**Arely Danae Rivera Pacheco**

## Descripción

Restaurante App es un sistema desarrollado en Python utilizando Programación Orientada a Objetos (POO). El proyecto permite administrar los productos de un restaurante mediante una estructura modular, aplicando los principios de herencia, encapsulación y polimorfismo.

El sistema registra productos del restaurante, diferenciándolos entre platillos y bebidas, además de administrar clientes mediante una clase independiente.

---

## Estructura del proyecto

```
restaurante_app/
│
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   ├── platillo.py
│   ├── bebida.py
│   └── cliente.py
│
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
│
└── main.py
```

---

## Herencia aplicada

La clase **Producto** es la clase padre del sistema. A partir de ella se crean las clases hijas:

- Platillo
- Bebida

Estas clases reutilizan los atributos y métodos de la clase Producto mediante el uso de `super()`.

---

## Encapsulación

El atributo **precio** se encuentra encapsulado utilizando `__precio`.

Para acceder o modificar su valor se utilizan los métodos:

- `obtener_precio()`
- `cambiar_precio()`

El método `cambiar_precio()` valida que el precio sea mayor que cero antes de realizar el cambio.

---

## Polimorfismo

El método `mostrar_informacion()` es sobrescrito en las clases **Platillo** y **Bebida**.

La clase **Restaurante** recorre la lista de productos y ejecuta el mismo método para todos los objetos, mostrando información diferente dependiendo del tipo de producto.

---

## Tecnologías utilizadas

- Python 3
- Programación Orientada a Objetos
- Git
- GitHub

---

## Cómo ejecutar el proyecto

1. Descargar o clonar el repositorio.
2. Abrir la carpeta del proyecto.
3. Ejecutar el archivo:

```
main.py
```

---

## Reflexión

La Programación Orientada a Objetos permite organizar mejor el código y facilitar su mantenimiento. Mediante la herencia se reutiliza código entre clases relacionadas, la encapsulación protege la información importante del sistema y el polimorfismo permite que diferentes objetos respondan de manera distinta al mismo método. Estos principios ayudan a desarrollar aplicaciones más ordenadas, reutilizables y fáciles de ampliar en futuros proyectos.