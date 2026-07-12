
def validar_codigo(codigo, productos):
    if not codigo or codigo.strip() == "":
        return False
    return codigo not in productos.keys()

def validar_nombre(nombre):
    return isinstance(nombre, str) and nombre.strip() != ""

def validar_categoria(categoria):
    return isinstance(categoria, str) and categoria.strip() != ""

def validar_marca(marca):
    return isinstance(marca, str) and marca.strip() != ""

def validar_peso(peso):
    try:
        valor = float(peso)
        return valor > 0
    except (ValueError, TypeError):
        return False

def validar_es_importado(respuesta):
    return isinstance(respuesta, str) and respuesta.lower() in ("s", "n")

def validar_es_para_cachorro(respuesta):
    return isinstance(respuesta, str) and respuesta.lower() in ("s", "n")

def validar_precio(precio):
    try:
        valor = int(precio)
        return valor > 0
    except (ValueError, TypeError):
        return False

def validar_unidades(unidades):
    try:
        valor = int(unidades)
        return valor >= 0
    except (ValueError, TypeError):
        return False

def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opción: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")

def buscar_codigo(codigo, productos):
    codigo_upper = codigo.strip().upper()
    for clave in productos:
        if clave.upper() == codigo_upper:
            return True
    return False

def obtener_clave_real(codigo, productos):
    codigo_upper = codigo.strip().upper()
    for clave in productos:
        if clave.upper() == codigo_upper:
            return clave
    return None

def unidades_categoria(categoria, productos, stock):
    total_unidades = 0
    for codigo, datos in productos.items():
        if datos[1].lower() == categoria.lower():
            total_unidades += stock[codigo][1]
    print(f"El total de unidades disponibles es: {total_unidades}")

def busqueda_precio(p_min, p_max, productos, stock):
    resultado = []
    for codigo, datos_stock in stock.items():
        precio = datos_stock[0]
        unidades = datos_stock[1]
        if p_min <= precio <= p_max and unidades != 0:
            nombre = productos[codigo][0]
            resultado.append(f"{nombre}--{codigo}")
    if resultado:
        resultado.sort()
        print(f"Los productos encontrados son: {resultado}")
    else:
        print("No hay productos en ese rango de precios.")

def actualizar_precio(codigo, nuevo_precio, productos, stock):
    if buscar_codigo(codigo, productos):
        clave_real = obtener_clave_real(codigo, productos)
        stock[clave_real][0] = nuevo_precio
        return True
    else:
        return False

def agregar_producto(codigo, nombre, categoria, marca, peso_kg,
                     es_importado, es_para_cachorro, precio, unidades,
                     productos, stock):
    
    if codigo.upper() in [k.upper() for k in productos.keys()]:
        return False
    
    codigo_upper = codigo.strip().upper()
    productos[codigo_upper] = [nombre, categoria, marca, peso_kg, es_importado, es_para_cachorro]
    stock[codigo_upper] = [precio, unidades]
    return True

def eliminar_producto(codigo, productos, stock):
    if clave_real is not None:
        del productos[clave_real]
        del stock[clave_real]
        return True
    else:
        return False

def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de productos por rango de precio")
    print("3. Actualizar precio de producto")
    print("4. Agregar producto")
    print("5. Eliminar producto")
    print("6. Salir")
    print("=====================================")

productos = {
    'M001': ['Alimento Premium', 'comida', 'DogPlus', 10, True, False],
    'M002': ['Arena Aglomerante', 'higiene', 'CatClean', 8, False, False],
    'M003': ['Snack Dental', 'snack', 'BiteJoy', 1, True, True],
    'M004': ['Shampoo Suave', 'higiene', 'PetCare', 0.5, False, True],
    'M005': ['Correa Nylon', 'accesorio', 'WalkPro', 0.3, True, False],
    'M006': ['Cama Mediana', 'accesorio', 'CozyPet', 2, False, False],
}

stock = {
    'M001': [32990, 12],
    'M002': [9990, 0],
    'M003': [5490, 25],
    'M004': [7990, 5],
    'M005': [11990, 7],
    'M006': [24990, 3],
}

while True:
    mostrar_menu()
    opcion = leer_opcion()

    if opcion == 1:
        categoria = input("Ingrese categoría a consultar: ")
        unidades_categoria(categoria, productos, stock)

    elif opcion == 2:
        while True:
            try:
                p_min = int(input("Ingrese precio mínimo: "))
                p_max = int(input("Ingrese precio máximo: "))
                if p_min < 0 or p_max < 0:
                    print("Los precios deben ser mayores o iguales a cero")
                    continue
                if p_min > p_max:
                    print("El precio mínimo debe ser menor o igual al máximo")
                    continue
                break
            except ValueError:
                print("Debe ingresar valores enteros")
        busqueda_precio(p_min, p_max, productos, stock)

    elif opcion == 3:
        while True:
            codigo = input("Ingrese código del producto: ")
            while True:
                try:
                    nuevo_precio = int(input("Ingrese nuevo precio: "))
                    if nuevo_precio > 0:
                        break
                    else:
                        print("El precio debe ser un entero positivo")
                except ValueError:
                    print("Debe ingresar un valor entero")
                    
            resultado = actualizar_precio(codigo, nuevo_precio, productos, stock)
            if resultado:
                print("Precio actualizado")
            else:
                print("El código no existe")
                
            respuesta = input("¿Desea actualizar otro precio (s/n)?: ")
            if respuesta.lower() == "n":
                break

    elif opcion == 4:
        codigo = input("Ingrese código del producto: ")
        nombre = input("Ingrese nombre: ")
        categoria = input("Ingrese categoría: ")
        marca = input("Ingrese marca: ")
        peso_input = input("Ingrese peso (kg): ")
        importado_input = input("¿Es importado? (s/n): ")
        cachorro_input = input("¿Es para cachorro? (s/n): ")
        precio_input = input("Ingrese precio: ")
        unidades_input = input("Ingrese unidades: ")

        if not validar_codigo(codigo, productos):
            print("Error: El código no es válido o ya existe.")
        elif not validar_nombre(nombre):
            print("Error: La categoría no puede estar vacía.")
        elif not validar_categoria(categoria):
            print("Error: El nombre no puede estar vacío.")
        elif not validar_marca(marca):
            print("Error: La marca no puede estar vacía.")
        elif not validar_peso(peso_input):
            print("Error: El peso debe ser un número mayor que cero.")
        elif not validar_es_importado(importado_input):
            print("Error: Debe ingresar 's' o 'n' para importación.")
        elif not validar_es_para_cachorro(cachorro_input):
            print("Error: Debe ingresar 's' o 'n' para cachorro.")
        elif not validar_precio(precio_input):
            print("Error: El precio debe ser un entero mayor que cero.")
        elif not validar_unidades(unidades_input):
            print("Error: Las unidades deben ser un entero mayor o igual a cero.")
        else:
            peso_kg = float(peso_input)
            es_importado = importado_input.lower() == "s"
            es_para_cachorro = cachorro_input.lower() == "s"
            precio = int(precio_input)
            unidades = int(unidades_input)

            resultado = agregar_producto(codigo, nombre, categoria, marca,
                                         peso_kg, es_importado, es_para_cachorro,
                                         precio, unidades, productos, stock)
            if resultado:
                print("Producto agregado")
            else:
                print("El código ya existe")

    elif opcion == 5:
        codigo = input("Ingrese código del producto: ")
        resultado = eliminar_producto(codigo, productos, stock)
        if resultado:
            print("Producto eliminado")
        else:
            print("El código no existe")

    elif opcion == 6:
        print("Programa finalizado.")
        break