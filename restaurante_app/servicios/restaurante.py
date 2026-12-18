# Módulo restaurante.py: gestiona las operaciones principales del restaurante.


class Restaurante:
    """Administra el menú de productos y los clientes registrados en el sistema."""

    def __init__(self, nombre, direccion):
        # Información general del restaurante y listas de gestión
        self.nombre = nombre
        self.direccion = direccion
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto):
        """Registra un nuevo producto en el menú del restaurante."""
        self.productos.append(producto)

    def registrar_cliente(self, cliente):
        """Registra un nuevo cliente en el sistema del restaurante."""
        self.clientes.append(cliente)

    def buscar_producto(self, codigo):
        """Busca un producto por su código y lo retorna, o None si no existe."""
        for producto in self.productos:
            if producto.codigo == codigo:
                return producto
        return None

    def buscar_cliente(self, id_cliente):
        """Busca un cliente por su ID y lo retorna, o None si no existe."""
        for cliente in self.clientes:
            if cliente.id_cliente == id_cliente:
                return cliente
        return None

    def asignar_producto_a_cliente(self, id_cliente, codigo_producto):
        """Asocia un producto registrado al pedido de un cliente registrado."""
        cliente = self.buscar_cliente(id_cliente)
        producto = self.buscar_producto(codigo_producto)

        if cliente is None:
            print(f"Error: no existe un cliente con ID {id_cliente}.")
            return
        if producto is None:
            print(f"Error: no existe un producto con código '{codigo_producto}'.")
            return

        cliente.agregar_producto(producto)

    def mostrar_menu(self):
        """Imprime en consola todos los productos registrados en el restaurante."""
        print(f"\n=== MENÚ DE {self.nombre.upper()} ===")
        if not self.productos:
            print("No hay productos registrados.")
        else:
            for producto in self.productos:
                print(producto)

    def mostrar_clientes(self):
        """Imprime en consola todos los clientes registrados."""
        print(f"\n=== CLIENTES REGISTRADOS EN {self.nombre.upper()} ===")
        if not self.clientes:
            print("No hay clientes registrados.")
        else:
            for cliente in self.clientes:
                print(cliente)

    def __str__(self):
        return (
            f"Restaurante '{self.nombre}' ({self.direccion}) | "
            f"Productos registrados: {len(self.productos)} | "
            f"Clientes registrados: {len(self.clientes)}"
        )
