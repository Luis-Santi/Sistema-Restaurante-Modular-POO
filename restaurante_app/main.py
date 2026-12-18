# Archivo principal de ejecución del sistema de gestión de restaurante.

# Importación de las clases desde los módulos correspondientes
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main():
    # 1. Crear el objeto principal del servicio Restaurante
    restaurante = Restaurante("Sabores del Oriente", "Av. Amazonas y 10 de Agosto")
    print(restaurante)

    # 2. Crear objetos Producto (platos, bebidas y postres)
    producto1 = Producto("P01", "Seco de pollo", "Plato fuerte", 5.50)
    producto2 = Producto("P02", "Encebollado", "Plato fuerte", 4.75)
    producto3 = Producto("B01", "Jugo de naranjilla", "Bebida", 1.50)
    producto4 = Producto("D01", "Tres leches", "Postre", 2.50, disponible=False)

    # 3. Agregar los productos al servicio Restaurante
    restaurante.agregar_producto(producto1)
    restaurante.agregar_producto(producto2)
    restaurante.agregar_producto(producto3)
    restaurante.agregar_producto(producto4)

    # Mostrar el menú registrado
    restaurante.mostrar_menu()

    # 4. Crear objetos Cliente y registrarlos en el restaurante
    cliente1 = Cliente(1, "Carlos Mendoza", "0991234567", mesa=4)
    cliente2 = Cliente(2, "María López", "0987654321")

    restaurante.registrar_cliente(cliente1)
    restaurante.registrar_cliente(cliente2)

    # 5. Simular la toma de pedidos usando el servicio Restaurante
    print("\n=== REGISTRO DE PEDIDOS ===")
    restaurante.asignar_producto_a_cliente(1, "P01")
    restaurante.asignar_producto_a_cliente(1, "B01")
    restaurante.asignar_producto_a_cliente(1, "D01")  # Producto agotado
    restaurante.asignar_producto_a_cliente(2, "P02")
    restaurante.asignar_producto_a_cliente(2, "B01")

    # 6. Actualizar disponibilidad de un producto y volver a intentar agregarlo
    print("\n=== ACTUALIZACIÓN DE DISPONIBILIDAD ===")
    producto4.cambiar_disponibilidad(True)
    print(f"Producto actualizado: {producto4}")
    restaurante.asignar_producto_a_cliente(2, "D01")

    # 7. Mostrar resumen general de clientes y detalle de sus pedidos
    restaurante.mostrar_clientes()

    print("\n=== RESUMEN DE PEDIDOS POR CLIENTE ===")
    cliente1.mostrar_pedido()
    print("-" * 40)
    cliente2.mostrar_pedido()

    print("\n=== ESTADO FINAL DEL SISTEMA ===")
    print(restaurante)


if __name__ == "__main__":
    main()
