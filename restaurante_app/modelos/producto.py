# Módulo producto.py: define la entidad Producto del restaurante.


class Producto:
    """Representa un plato, bebida o postre disponible en el restaurante."""

    def __init__(self, codigo, nombre, categoria, precio, disponible=True):
        # Atributos principales de cada producto del menú
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.disponible = disponible

    def cambiar_disponibilidad(self, disponible):
        """Actualiza si el producto está disponible o agotado."""
        self.disponible = disponible

    def __str__(self):
        # Representación legible del producto al imprimirlo en consola
        estado = "Disponible" if self.disponible else "Agotado"
        return (
            f"[{self.codigo}] {self.nombre} ({self.categoria}) - "
            f"${self.precio:.2f} | Estado: {estado}"
        )
