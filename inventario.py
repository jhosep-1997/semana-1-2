# ============================================================
# TASK 2 - Entrada de datos (variables en Python)
# ============================================================

# Solicitar el nombre del producto (string, no requiere conversión)
nombre = input("Ingrese el nombre del producto: ")

# Solicitar el precio unitario con validación
# Si el usuario ingresa un valor inválido, se muestra un mensaje y se vuelve a pedir
while True:
    precio_texto = input("Ingrese el precio unitario: ")
    try:
        precio = float(precio_texto)
        break
    except ValueError:
        print("Error: el precio debe ser un número (ejemplo: 1500 o 2.99). Intente de nuevo.")

# Solicitar la cantidad con validación
# Si el usuario ingresa un valor inválido, se muestra un mensaje y se vuelve a pedir
while True:
    cantidad_texto = input("Ingrese la cantidad de unidades: ")
    try:
        cantidad = int(cantidad_texto)
        break
    except ValueError:
        print("Error: la cantidad debe ser un número entero (ejemplo: 3 o 10). Intente de nuevo.")


# ============================================================
# TASK 3 - Operación matemática (costo total)
# ============================================================

# Calcular el costo total multiplicando precio por cantidad
# Esta operación se realiza DESPUÉS de validar los datos de entrada
costo_total = precio * cantidad


# ============================================================
# TASK 4 - Mostrar resultados en consola
# ============================================================

# Mostrar los datos del producto y el costo total de forma clara
print()
print("========================================")
print(f"Producto: {nombre} | Precio: {precio} | Cantidad: {cantidad} | Total: {costo_total}")
print("========================================")


# ============================================================
# TASK 5 - Documentación del código
# ============================================================
# Este programa registra un producto en un inventario simple.
# Solicita al usuario el nombre, precio y cantidad del producto.
# Valida que el precio sea un número decimal y la cantidad sea un número entero.
# Si el usuario ingresa un dato inválido, muestra un mensaje de error y pide el dato nuevamente.
# Luego calcula el costo total (precio × cantidad) y muestra todos los datos en consola.
