import modulo

# ---------------------------------------------------------------------
# LECTURA DE OPCIONES Y DATOS NUMERICOS (con manejo de excepciones)
# ---------------------------------------------------------------------

def leer_opcion():
    while True:
        try:
            opcion = int(input("Seleccione una opcion: "))
            if 1 <= opcion <= 7:
                return opcion
            print("Debe seleccionar una opcion valida")
        except ValueError:
            print("Debe seleccionar una opcion valida")


def leer_entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Debe ingresar un numero entero valido")


def mostrar_menu():
    print("\n========== MENU PRINCIPAL ==========")
    print("1. Stock por categoria")
    print("2. Buscar productos por rango de precio")
    print("3. Actualizar precio")
    print("4. Agregar producto")
    print("5. Eliminar producto")
    print("6. Mostrar productos")
    print("7. Salir")
    print("===================================")


# ---------------------------------------------------------------------
# OPCION 1 - STOCK POR CATEGORIA


def opcion_stock_categoria(productos, inventario):
    categoria = input("Ingrese la categoria a consultar: ")
    modulo.stock_categoria(categoria, productos, inventario)


# ---------------------------------------------------------------------
# OPCION 2 - BUSCAR POR RANGO DE PRECIO


def opcion_buscar_precio(productos, inventario):
    precio_min = leer_entero("Ingrese precio minimo: ")
    precio_max = leer_entero("Ingrese precio maximo: ")
    modulo.buscar_precio(precio_min, precio_max, productos, inventario)


# ---------------------------------------------------------------------
# OPCION 3 - ACTUALIZAR PRECIO


def opcion_actualizar_precio(productos):
    continuar = "s"
    while continuar.strip().lower() == "s":
        codigo = input("Ingrese el codigo del producto: ")

        if modulo.buscar_codigo(codigo, productos):
            nuevo_precio = leer_entero("Ingrese el nuevo precio: ")
            modulo.actualizar_precio(codigo, nuevo_precio, productos)
            print("Precio actualizado correctamente.")
        else:
            print("Codigo inexistente")

        continuar = input("Desea actualizar otro precio? (s/n): ")


# ---------------------------------------------------------------------
# OPCION 4 - AGREGAR PRODUCTO


def opcion_agregar_producto(productos, inventario):
    while True:
        codigo = input("Ingrese codigo: ")
        if modulo.validar_codigo(codigo, productos):
            break
        print("Codigo invalido o ya existente")

    while True:
        nombre = input("Ingrese nombre: ")
        if modulo.validar_nombre(nombre):
            break
        print("El nombre no puede estar vacio")

    while True:
        categoria = input("Ingrese categoria: ")
        if modulo.validar_categoria(categoria):
            break
        print("La categoria no puede estar vacia")

    while True:
        try:
            precio = int(input("Ingrese precio: "))
            if modulo.validar_precio(precio):
                break
            print("El precio debe ser un numero entero mayor que cero")
        except ValueError:
            print("Debe ingresar un numero entero valido")

    while True:
        opcion_disp = input("Disponible? (s/n): ")
        if modulo.validar_disponible(opcion_disp):
            disponible = opcion_disp.strip().lower() == "s"
            break
        print("Debe ingresar 's' o 'n'")

    while True:
        try:
            stock = int(input("Ingrese stock: "))
            if modulo.validar_stock(stock):
                break
            print("El stock debe ser un numero entero mayor o igual a cero")
        except ValueError:
            print("Debe ingresar un numero entero valido")

    while True:
        try:
            vendidos = int(input("Ingrese cantidad vendida: "))
            if modulo.validar_vendidos(vendidos):
                break
            print("Los vendidos deben ser un numero entero mayor o igual a cero")
        except ValueError:
            print("Debe ingresar un numero entero valido")

    agregado = modulo.agregar_producto(
        codigo, nombre, categoria, precio, disponible,
        stock, vendidos, productos, inventario
    )

    if agregado:
        print("Producto agregado correctamente.")
    else:
        print("El codigo ya existe.")


# ---------------------------------------------------------------------
# OPCION 5 - ELIMINAR PRODUCTO


def opcion_eliminar_producto(productos, inventario):
    codigo = input("Ingrese el codigo del producto a eliminar: ")
    if modulo.eliminar_producto(codigo, productos, inventario):
        print("Producto eliminado correctamente.")
    else:
        print("Codigo inexistente")


# ---------------------------------------------------------------------
# PROGRAMA PRINCIPAL


def main():
    # Los diccionarios se crean unicamente aqui y se pasan como parametros.
    productos = {
        "P101": ["Cuaderno", "Papeleria", 2490, True],
        "P102": ["Lapiz", "Papeleria", 590, True],
        "P103": ["Botella", "Accesorios", 6990, False],
        "P104": ["Mochila", "Accesorios", 24990, True],
    }

    inventario = {
        "P101": [30, 15],
        "P102": [120, 50],
        "P103": [0, 10],
        "P104": [8, 25],
    }

    while True:
        mostrar_menu()
        opcion = leer_opcion()

        if opcion == 1:
            opcion_stock_categoria(productos, inventario)
        elif opcion == 2:
            opcion_buscar_precio(productos, inventario)
        elif opcion == 3:
            opcion_actualizar_precio(productos)
        elif opcion == 4:
            opcion_agregar_producto(productos, inventario)
        elif opcion == 5:
            opcion_eliminar_producto(productos, inventario)
        elif opcion == 6:
            modulo.mostrar_productos(productos, inventario)
        elif opcion == 7:
            print("Saliendo del sistema...")
            break


if __name__ == "__main__":
    main()
