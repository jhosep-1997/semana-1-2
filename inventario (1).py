# ============================================================
# SISTEMA DE INVENTARIO - Gestión de productos con Python
# Objetivo: Practicar condicionales, bucles, listas,
# diccionarios y funciones para administrar un inventario.
# ============================================================

# Lista global donde se guardarán todos los productos
inventario = []


# -----------------------------------------------------------
# TASK 5 - Función: agregar_producto
# Pide al usuario el nombre, precio y cantidad de un producto,
# lo guarda como diccionario y lo agrega a la lista inventario.
# -----------------------------------------------------------
def agregar_producto():
    print("\n--- Agregar Producto ---")
    nombre = input("Nombre del producto: ")

    # Validar que el precio sea un número válido
    while True:
        precio_texto = input("Precio del producto: ")
        if precio_texto.isdigit():
            precio = int(precio_texto)
            break
        else:
            print("Error: el precio debe ser un número entero. Intenta de nuevo.")

    # Validar que la cantidad sea un número válido
    while True:
        cantidad_texto = input("Cantidad del producto: ")
        if cantidad_texto.isdigit():
            cantidad = int(cantidad_texto)
            break
        else:
            print("Error: la cantidad debe ser un número entero. Intenta de nuevo.")

    # Crear el diccionario del producto y agregarlo al inventario
    # TASK 2 - Cada producto se guarda como diccionario dentro de la lista
    producto = {"nombre": nombre, "precio": precio, "cantidad": cantidad}
    inventario.append(producto)

    print(f"Producto '{nombre}' agregado correctamente.")


# -----------------------------------------------------------
# TASK 5 - Función: mostrar_inventario
# Recorre la lista inventario con un bucle for y muestra
# cada producto en un formato claro. Si está vacío, avisa.
# -----------------------------------------------------------
def mostrar_inventario():
    print("\n--- Inventario ---")

    # TASK 3 - Verificar si el inventario tiene productos
    if len(inventario) == 0:
        print("El inventario está vacío.")
    else:
        # TASK 3 - Recorrer el inventario con for y mostrar cada producto
        for producto in inventario:
            print(
                f"Producto: {producto['nombre']} | "
                f"Precio: {producto['precio']} | "
                f"Cantidad: {producto['cantidad']}"
            )


# -----------------------------------------------------------
# TASK 5 - Función: calcular_estadisticas
# Calcula el valor total del inventario (precio × cantidad)
# y la cantidad total de productos registrados.
# -----------------------------------------------------------
def calcular_estadisticas():
    print("\n--- Estadísticas ---")

    # Si el inventario está vacío no hay nada que calcular
    if len(inventario) == 0:
        print("No hay productos en el inventario para calcular estadísticas.")
        return

    # TASK 4 - Sumar precio × cantidad de cada producto
    valor_total = 0
    for producto in inventario:
        valor_total = valor_total + (producto["precio"] * producto["cantidad"])

    # TASK 4 - Contar cuántos productos hay en el inventario
    total_productos = len(inventario)

    print(f"Valor total del inventario: {valor_total}")
    print(f"Total de productos registrados: {total_productos}")


# -----------------------------------------------------------
# TASK 1 y TASK 2 - Menú principal envuelto en un bucle while
# El programa sigue corriendo hasta que el usuario elija salir.
# Se usan if, elif y else para procesar la opción elegida.
# -----------------------------------------------------------
def menu():
    print("\n¡Bienvenido al Sistema de Inventario!")

    # TASK 2 - Bucle while que mantiene el menú activo
    while True:
        # TASK 1 - Mostrar las opciones del menú
        print("\n--- Menú Principal ---")
        print("1. Agregar producto")
        print("2. Mostrar inventario")
        print("3. Calcular estadísticas")
        print("4. Salir")

        opcion = input("Elige una opción (1-4): ")

        # TASK 1 - Condicionales para procesar la opción elegida
        if opcion == "1":
            agregar_producto()
        elif opcion == "2":
            mostrar_inventario()
        elif opcion == "3":
            calcular_estadisticas()
        elif opcion == "4":
            print("Saliendo del sistema. ¡Hasta luego!")
            break
        else:
            # TASK 1 - Manejo de opción inválida sin cerrar el programa
            print("Opción inválida. Por favor elige entre 1 y 4.")


# -----------------------------------------------------------
# Punto de entrada del programa
# -----------------------------------------------------------
menu()

# -----------------------------------------------------------
# RESUMEN DE LA SEMANA:
# Se construyó un sistema de inventario que practica los
# conceptos fundamentales de Python: condicionales (if/elif/else),
# bucles (while y for), listas de diccionarios y funciones.
# El programa permite agregar productos, mostrar el inventario
# y calcular estadísticas, todo dentro de un menú interactivo
# que valida entradas incorrectas sin cerrarse.
# -----------------------------------------------------------
