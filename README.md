# Sistema Básico de Gestión de Restaurante (POO en Python)

## Datos del estudiante
- **Nombre completo:** Luis Eduardo Santi Túquerez
- **Universidad:** Universidad Estatal Amazónica (UEA)
- **Carrera:** Tecnologías de la Información — Paralelo G
- **Asignatura:** Programación Orientada a Objetos

## Descripción del sistema
Este proyecto implementa un sistema básico de gestión para un restaurante aplicando los fundamentos de la Programación Orientada a Objetos (POO) en Python, organizado en módulos independientes.

El sistema permite registrar productos del menú (platos, bebidas y postres), registrar clientes, gestionar la disponibilidad de cada producto, asignar productos a los pedidos de los clientes, calcular el total a pagar y mostrar la información organizada en consola.

## Estructura del proyecto
```text
Sistema-Restaurante-Modular-POO/
├── restaurante_app/
│   ├── modelos/
│   │   ├── producto.py
│   │   └── cliente.py
│   ├── servicios/
│   │   └── restaurante.py
│   └── main.py
└── README.md
```

- **`modelos/producto.py`**: contiene la clase `Producto`, encargada de representar cada producto del restaurante con sus atributos (`codigo`, `nombre`, `categoria`, `precio`, `disponible`), el método `cambiar_disponibilidad()` y su representación en texto mediante `__str__()`.
- **`modelos/cliente.py`**: contiene la clase `Cliente`, encargada de representar a cada cliente (`id_cliente`, `nombre`, `telefono`, `mesa`, `pedido`), con métodos para agregar productos disponibles a su pedido (`agregar_producto()`), calcular el total (`calcular_total()`), mostrar el detalle (`mostrar_pedido()`) y su representación con `__str__()`.
- **`servicios/restaurante.py`**: contiene la clase `Restaurante`, que actúa como capa de servicio para almacenar y administrar las listas de productos y clientes, buscar registros, asignar productos a clientes y mostrar el menú y los clientes en consola.
- **`main.py`**: es el archivo principal de ejecución. Importa las clases desde `modelos` y `servicios`, crea los objetos de prueba, ejecuta las operaciones principales y presenta los resultados en consola.

## Ejecución del programa
Desde la carpeta `restaurante_app/`, ejecutar:

```bash
python main.py
```

## Reflexión sobre la modularización y separación de responsabilidades
Organizar un proyecto en módulos y separar responsabilidades permite que cada archivo cumpla una función clara y específica: los modelos solo representan las entidades del problema, el servicio coordina las operaciones del sistema y `main.py` se encarga de iniciar la ejecución.

Aunque el programa actual es sencillo, trabajar de forma modular evita tener todo el código amontonado en un solo archivo, facilita encontrar y corregir errores, hace que el código sea más ordenado para leer y permite ampliar el sistema en el futuro (por ejemplo, añadiendo nuevos modelos o servicios) sin desordenar lo que ya funciona.
