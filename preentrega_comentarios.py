# Pre entrega de proyecto

productos = []      # lista donde se almacenan los productos por nombre, categoria y precio

def agregar_producto():     # agregar un producto opcion 1
    
    print("\n Agregar un producto: ")     # imprime mensaje agregar un producto
    while True:     # bucle infinito hasta ingresar un nombre válido
        nombre = input("Ingrese el nombre del producto: ").strip()      # solicita nombre y elimina espacios vacios al principio y final del texto strip() 
        if nombre == "":        # verifica que el nombre no esté vacío
            print("Error: el nombre no puede estar vacío.")     # imprime mensaje de error
        elif not nombre.replace(" ", "").isalpha():     # elimina espacios internos replace(" ", "") y verifica que el texto contiene unicamente letras isalpha()
            print("Error: el nombre debe contener solo letras.")     # imprime mensaje de error            
        else:    
            break       # si el dato es correcto sale del bucle

    while True:      # bucle infinito hasta ingresar una categoría válida
        categoria = input("Ingrese la categoría: ").strip()     # solicita categoria y elimina espacios vacios al principio y final del texto strip()
        if categoria == "":     # verifica que no esté vacío
            print("Error: la categoría no puede estar vacía.")      # imprime mensaje de error
        elif not categoria.isalpha():       # verifica que el texto contiene unicamente letras isalpha()
            print("Error: la categoria debe contener solo letras.")     # imprime mensaje de error            
        else:    
            break       # si el dato es correcto sale del bucle

    while True:     # bucle infinito hasta ingresar un número válido
        precio = input("Ingrese el precio (sin centavos): ")        # solicita el precio
        if precio.isdigit():        # verifica que el texto contiene unicamente números isdigit()
            precio = int(precio)        # convierte el texto a número entero
            break       # si el dato es correcto sale del bucle
        else:
            print("Error: debe ingresar solo números enteros.")     # imprime mensaje de error

    producto = [nombre, categoria, precio]      # crea sublista con los datos ingresados por producto
    productos.append(producto)      # agrega un elemento al final de la lista principal append()
    print("\n _ _Producto agregado correctamente_ _")       # imprime mensaje de confirmación


def mostrar_productos():        # mostrar los productos opcion 2

    print("\n Mostar los productos: ")       # imprime mensaje mostrar los productos
    if len(productos) == 0:     # devuelve la cantidad de elementos de la lista len()
        print("No existen productos ingresados para mostrar, utilice la opcion 1.")      # mensaje sino existen productos ingresados
    else:
        contador = 1        # variable contador para numerar productos
        for producto in productos:      # recorre cada producto de la lista
            print(
                f"Producto {contador:<3} | "        # muestra la posiscion del producto y alinea el número ocupando 3 espacios :<3
                f"Nombre: {producto[0]:<15} | "     # # muestra el nombre y alinea el texto a la izquierda ocupando 15 espacios :<15 
                f"Categoría: {producto[1]:<15} | "      # muestra la categoría alineada y alinea la categoría usando 15 espacios :<15 
                f"Precio: ${producto[2]}"       # muestra el precio del producto
            )       # imprime los datos ingresados en una sola línea por producto
            contador += 1       # incrementa el contador en 1


def buscar_producto():      # buscar un producto opcion 3
    
    print("\n Buscar un producto: ")      # imprime mensaje buscar un producto
    nombre_buscar = input("Ingrese el nombre a buscar: ").strip()       # solicita el nombre a buscar y elimina espacios vacíos al inicio y final strip()
    encontrado = False      # variable booleana para saber si se encontró el producto
    for posicion, producto in enumerate(productos, start=1):      # recorre la lista para obtener: posicion - numero de posicion y producto - contenido del producto enumerate()
        if nombre_buscar.lower() in producto[0].lower():        # covierte el texto a minusculas para busca coincidencias ignorando mayúsculas lower()
            print(
                f"\nPosición: {posicion:<3} | "     # muestra la posiscion del producto y alinea el número ocupando 3 espacios :<3
                f"Nombre: {producto[0]:<15} | "        # muestra el nombre y alinea el texto a la izquierda ocupando 15 espacios :<15
                f"Categoría: {producto[1]:<15} | "      # muestra la categoría alineada y alinea la categoría usando 15 espacios :<15
                f"Precio: ${producto[2]}"       # muestra el precio del producto
            )       # imprime el producto encontrado
            encontrado = True       # cambia la variable a verdadero si encontró coincidencias
    if not encontrado:      # sino encuntra coincidencias significa que sigue siendo falso
        print("No se encontraron resultados, sin coincidencias, vuelva a intentarlo.")       # imprime mensaje no se encontraron resultados.


def eliminar_producto():        # eliminar un producto opcion 4
    
    print("\n Eliminar un producto: ")     # imprime mensaje eliminar un producto
    if len(productos) == 0:     # devuelve la cantidad de elementos de la lista len()
        print("No hay productos para eliminar, utilice la opcion 1.")        # imprime mensaje si la lista está vacía
        return      # finaliza la función inmediatamente return
    mostrar_productos()     # muestra los productos antes de eliminar
    while True:     # bucle infinito hasta ingresar un número válido
        opcion = input("\nIngrese el número del producto a eliminar: ")     # solicita el número del producto
        if opcion.isdigit():        # verifica si es un número
            opcion = int(opcion)        # convierte a entero
            if 1 <= opcion <= len(productos):       # verifica si está dentro del rango correcto
                producto_eliminado = productos.pop(opcion - 1)      # elimina un elemento de la lista segun su posicion pop()
                print(f"Producto '{producto_eliminado[0]}' eliminado correctamente.")       # imprime mensaje de confirmación
                break       # sale del bucle
            else:
                print("Error: número inexistente.")      # imprime mensaje de error
        else:
            print("Error: debe ingresar el número del producto.")     # imprime mensaje de error


while True:     # bucle del programa

    print("\n" + "=*" * 30)
    print("Bien venido al sistema de gestion basica de productos")      # imprime mensaje de bien venida
    print("=." * 30)
    print("1 Agregar un producto")      # imprime mensaje agregar un producto
    print("2 Mostrar los productos")        # imprime mensaje mostrar los productos
    print("3 Buscar un producto")       # imprime mensaje buscar un producto
    print("4 Eliminar un producto")     # imprime mensaje eliminar un producto
    print("# Salir de la app")      # imprime mensaje salir de la app

    opcion = input("Favor de seleccionar una opción: ")       # solicita ingresar una opción
    if opcion == "1":       # si selecciona 1
        agregar_producto()      # llama a función agregar producto
    elif opcion == "2":     # si selecciona 2
        mostrar_productos()     # llama a funcion mostrar productos
    elif opcion == "3":     # si selecciona 3
        buscar_producto()        # llama a funcion buscar producto
    elif opcion == "4":     # si selecciona 4
        eliminar_producto()     # llama a funcion eliminar producto
    elif opcion == "#":     # si selecciona #
        print("Saliendo de la app, mil gracias por su participacion...!!! ")        # imprime mensaje de salida y despedida
        break       # salir del programa
    else:       # si selecciona cualquier otro caracter
        print("Error: opción seleccionada incorrecta.")        # imprime mensaje de error