# Módulo cliente.py: define la entidad Cliente del restaurante.


class Cliente:
    """Representa a un cliente que realiza un pedido en el restaurante."""

    def __init__(self, id_cliente, nombre, telefono, mesa=None):
        # Datos de identificación y ubicación del cliente
        self.id_cliente = id_cliente
        self.nombre = nombre
        self.telefono = telefono
        self.mesa = mesa
        # Lista para almacenar los objetos Producto que solicita el cliente
        self.pedido = []

    def agregar_producto(self, producto):
        """Agrega un producto al pedido del cliente si está disponible."""
        if producto.disponible:
            self.pedido.append(producto)
            print(f"Producto '{producto.nombre}' agregado al pedido de {self.nombre}.")
        else:
            print(
                f"No se pudo agregar '{producto.nombre}' al pedido de {self.nombre}: "
                "el producto está agotado."
            )

    def calcular_total(self):
        """Calcula y devuelve el valor total del pedido del cliente."""
        total = 0.0
        for producto in self.pedido:
            total += producto.precio
        return total

    def mostrar_pedido(self):
        """Muestra en consola el detalle de los productos pedidos y el total."""
        print(f"Detalle del pedido de {self.nombre} (ID: {self.id_cliente}):")
        if not self.pedido:
            print("  - Aún no tiene productos en su pedido.")
        else:
            for producto in self.pedido:
                print(f"  - {producto.nombre} (${producto.precio:.2f})")
            print(f"  Total a pagar: ${self.calcular_total():.2f}")

    def __str__(self):
        # Muestra si el cliente ocupa una mesa o si es pedido para llevar
        ubicacion = f"Mesa {self.mesa}" if self.mesa is not None else "Para llevar"
        return (
            f"Cliente #{self.id_cliente}: {self.nombre} | Tel: {self.telefono} | "
            f"{ubicacion} | Productos pedidos: {len(self.pedido)}"
        )
