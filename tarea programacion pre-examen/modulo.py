"""
modulo.py
Funciones de validacion, busqueda y transaccion para el sistema
de gestion de productos e inventario.

Reglas del proyecto:
- Ninguna funcion de este modulo usa variables globales.
- Las funciones validar_... SOLO retornan True/False (no imprimen nada).
- Las funciones de listado/busqueda que deben "mostrar el resultado en
  pantalla" (stock_categoria, buscar_precio, mostrar_productos) si imprimen,
  porque asi lo exige el enunciado para esas funciones especificas.
"""


# ---------------------------------------------------------------------
# FUNCIONES DE VALIDACION (solo retornan True/False)


def validar_codigo(codigo, productos):
    """Codigo no vacio, sin solo espacios, y que no exista previamente."""
    if codigo.strip() == "":
        return False
    for clave in productos.keys():
        if clave.upper() == codigo.strip().upper():
            return False
    return True


def validar_nombre(nombre):
    return nombre.strip() != ""


def validar_categoria(categoria):
    return categoria.strip() != ""


def validar_precio(precio):
    return precio > 0


def validar_disponible(opcion):
    """Valido solo si el usuario ingreso 's' o 'n' (sin importar mayusculas)."""
    return opcion.strip().lower() in ("s", "n")


def validar_stock(stock):
    return stock >= 0


def validar_vendidos(vendidos):
    return vendidos >= 0


# ---------------------------------------------------------------------
# FUNCIONES AUXILIARES


def obtener_clave_real(codigo, productos):
    """Devuelve la llave real del diccionario (respetando su formato original)
    que coincide de forma case-insensitive con 'codigo', o None si no existe."""
    for clave in productos.keys():
        if clave.upper() == codigo.strip().upper():
            return clave
    return None


def buscar_codigo(codigo, productos):
    """Retorna True/False segun si el codigo existe (case-insensitive)."""
    return obtener_clave_real(codigo, productos) is not None


# ---------------------------------------------------------------------
# OPCION 1 - STOCK POR CATEGORIA

def stock_categoria(categoria, productos, inventario):
    total_stock = 0
    encontrados = False

    for codigo, datos in productos.items():
        if datos[1].strip().upper() == categoria.strip().upper():
            encontrados = True
            total_stock += inventario[codigo][0]

    print("\n--- STOCK POR CATEGORIA ---")
    if encontrados:
        print(f"Categoria: {categoria}")
        print(f"Stock total disponible: {total_stock}")
    else:
        print("No existen productos registrados en esa categoria.")


# ---------------------------------------------------------------------
# OPCION 2 - BUSCAR PRODUCTOS POR RANGO DE PRECIO


def buscar_precio(precio_min, precio_max, productos, inventario):
    resultados = []

    for codigo, datos in productos.items():
        nombre = datos[0]
        precio = datos[2]
        stock = inventario[codigo][0]
        if precio_min <= precio <= precio_max and stock > 0:
            resultados.append((nombre, codigo))

    resultados.sort(key=lambda item: item[0].lower())

    print("\n--- PRODUCTOS EN RANGO DE PRECIO ---")
    if resultados:
        for nombre, codigo in resultados:
            print(f"{nombre}--{codigo}")
    else:
        print("No se encontraron productos disponibles en ese rango de precio.")


# ---------------------------------------------------------------------
# OPCION 3 - ACTUALIZAR PRECIO


def actualizar_precio(codigo, nuevo_precio, productos):
    clave = obtener_clave_real(codigo, productos)
    if clave is None:
        return False
    productos[clave][2] = nuevo_precio
    return True


# ---------------------------------------------------------------------
# OPCION 4 - AGREGAR PRODUCTO (funcion de transaccion, no imprime)


def agregar_producto(codigo, nombre, categoria, precio, disponible,
                      stock, vendidos, productos, inventario):
    if not validar_codigo(codigo, productos):
        return False

    productos[codigo] = [nombre, categoria, precio, disponible]
    inventario[codigo] = [stock, vendidos]
    return True


# ---------------------------------------------------------------------
# OPCION 5 - ELIMINAR PRODUCTO


def eliminar_producto(codigo, productos, inventario):
    clave = obtener_clave_real(codigo, productos)
    if clave is None:
        return False

    del productos[clave]
    del inventario[clave]
    return True


# ---------------------------------------------------------------------
# OPCION 6 - MOSTRAR PRODUCTOS


def mostrar_productos(productos, inventario):
    print("\n--- LISTADO DE PRODUCTOS ---")
    if not productos:
        print("No hay productos registrados.")
        return

    for codigo, datos in productos.items():
        print(f"CODIGO: {codigo}")
        print("--------------------------")
        print(f"Nombre: {datos[0]}")
        print(f"Categoria: {datos[1]}")
        print(f"Precio: ${datos[2]}")
        print(f"Disponible: {datos[3]}")
        print(f"Stock: {inventario[codigo][0]}")
        print(f"Vendidos: {inventario[codigo][1]}")
        print("--------------------------")
