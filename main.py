# Entrega final - Gestion de stock simple

try:
    from colorama import Fore, Style, init
    init(autoreset=True)
    color_ok = True
except ImportError:
    class Vacios:
        RED = ""
        GREEN = ""
        YELLOW = ""
        CYAN = ""
        RESET_ALL = ""
    Fore = Vacios()
    Style = Vacios()
    color_ok = False


stock = []
proximo_id = 1


def mostrar_item(p):
    print(
        f"{Fore.CYAN}ID {p['id']}{Style.RESET_ALL} | "
        f"{Fore.YELLOW}{p['nombre']}{Style.RESET_ALL} | "
        f"Cat: {p['categoria']} | "
        f"Cant: {p['cantidad']} | "
        f"Precio: ${p['precio']}"
    )
    print(f"   Desc: {p['descripcion']}")


def main():
    global proximo_id

    if not color_ok:
        print("Instalá colorama con: pip install colorama")

    sigue_abierto = True
    while sigue_abierto:
        print(f"\n{Fore.CYAN}=== MENU STOCK ==={Style.RESET_ALL}")
        print("1. Registrar producto")
        print("2. Ver productos")
        print("3. Actualizar producto (ID)")
        print("4. Eliminar producto (ID)")
        print("5. Buscar producto")
        print("6. Reporte stock bajo")
        print("7. Salir")

        op = input("Elegi una opcion: ").strip()

        # 1. Registrar
        if op == "1":
            nombre = ""
            while not nombre:
                nombre = input("Nombre: ").strip()
                if not nombre:
                    print(f"{Fore.RED}El nombre no puede estar vacio.")

            descripcion = ""
            while not descripcion:
                descripcion = input("Descripcion: ").strip()
                if not descripcion:
                    print(f"{Fore.RED}La descripcion no puede estar vacia.")

            categoria = ""
            while not categoria:
                categoria = input("Categoria: ").strip()
                if not categoria:
                    print(f"{Fore.RED}La categoria no puede estar vacia.")

            cantidad = -1
            while cantidad < 0:
                cant_txt = input("Cantidad (0 o mas): ").strip()
                if cant_txt.isdigit():
                    cantidad = int(cant_txt)
                else:
                    print(f"{Fore.RED}Ingresá un numero entero valido.")

            precio = 0
            while precio <= 0:
                precio_txt = input("Precio (mayor a 0): ").strip()
                if precio_txt.isdigit() and int(precio_txt) > 0:
                    precio = int(precio_txt)
                else:
                    print(f"{Fore.RED}Ingresá un precio entero mayor a 0.")

            producto = {
                "id": proximo_id,
                "nombre": nombre,
                "descripcion": descripcion,
                "categoria": categoria,
                "cantidad": cantidad,
                "precio": precio,
            }
            stock.append(producto)
            proximo_id += 1
            print(f"{Fore.GREEN}Producto agregado con ID {producto['id']}.")

        # 2. Listar
        elif op == "2":
            if not stock:
                print(f"{Fore.YELLOW}No hay productos cargados.")
            else:
                print(f"\n{Fore.GREEN}--- Productos ---{Style.RESET_ALL}")
                for p in stock:
                    mostrar_item(p)

        # 3. Actualizar por ID
        elif op == "3":
            if not stock:
                print(f"{Fore.YELLOW}No hay productos para actualizar.")
            else:
                id_txt = input("ID del producto a actualizar: ").strip()
                if not id_txt.isdigit():
                    print(f"{Fore.RED}ID invalido.")
                else:
                    id_buscado = int(id_txt)
                    encontrado = None
                    for p in stock:
                        if p["id"] == id_buscado:
                            encontrado = p
                            break

                    if not encontrado:
                        print(f"{Fore.RED}No se encontro el ID {id_buscado}.")
                    else:
                        mostrar_item(encontrado)
                        print("(Dejá vacio y apretá Enter para mantener el valor)")

                        nuevo_nombre = input(f"Nuevo nombre [{encontrado['nombre']}]: ").strip()
                        if nuevo_nombre:
                            encontrado["nombre"] = nuevo_nombre

                        nueva_desc = input(f"Nueva descripcion [{encontrado['descripcion']}]: ").strip()
                        if nueva_desc:
                            encontrado["descripcion"] = nueva_desc

                        nueva_cat = input(f"Nueva categoria [{encontrado['categoria']}]: ").strip()
                        if nueva_cat:
                            encontrado["categoria"] = nueva_cat

                        nueva_cant = input(f"Nueva cantidad [{encontrado['cantidad']}]: ").strip()
                        if nueva_cant:
                            if nueva_cant.isdigit():
                                encontrado["cantidad"] = int(nueva_cant)
                            else:
                                print(f"{Fore.YELLOW}Cantidad invalida, se mantuvo la anterior.")

                        nuevo_precio = input(f"Nuevo precio [{encontrado['precio']}]: ").strip()
                        if nuevo_precio:
                            if nuevo_precio.isdigit() and int(nuevo_precio) > 0:
                                encontrado["precio"] = int(nuevo_precio)
                            else:
                                print(f"{Fore.YELLOW}Precio invalido, se mantuvo el anterior.")

                        print(f"{Fore.GREEN}Producto actualizado.")

        # 4. Eliminar por ID
        elif op == "4":
            if not stock:
                print(f"{Fore.YELLOW}No hay productos para eliminar.")
            else:
                id_txt = input("ID del producto a eliminar: ").strip()
                if not id_txt.isdigit():
                    print(f"{Fore.RED}ID invalido.")
                else:
                    id_buscado = int(id_txt)
                    eliminado = False
                    for i, p in enumerate(stock):
                        if p["id"] == id_buscado:
                            stock.pop(i)
                            eliminado = True
                            print(f"{Fore.GREEN}Producto '{p['nombre']}' eliminado.")
                            break
                    if not eliminado:
                        print(f"{Fore.RED}No existe producto con ID {id_buscado}.")

        # 5. Buscar (por ID, nombre o categoria)
        elif op == "5":
            if not stock:
                print(f"{Fore.YELLOW}No hay productos para buscar.")
            else:
                print("1. Buscar por ID")
                print("2. Buscar por nombre")
                print("3. Buscar por categoria")
                tipo = input("Elegi tipo de busqueda: ").strip()

                if tipo == "1":
                    id_txt = input("ID: ").strip()
                    if id_txt.isdigit():
                        id_buscado = int(id_txt)
                        hay = False
                        for p in stock:
                            if p["id"] == id_buscado:
                                mostrar_item(p)
                                hay = True
                        if not hay:
                            print(f"{Fore.YELLOW}No se encontro ese ID.")
                    else:
                        print(f"{Fore.RED}Ingresá un numero.")

                elif tipo == "2":
                    texto = input("Nombre a buscar: ").strip().lower()
                    hay = False
                    for p in stock:
                        if texto in p["nombre"].lower():
                            mostrar_item(p)
                            hay = True
                    if not hay:
                        print(f"{Fore.YELLOW}No hubo coincidencias.")

                elif tipo == "3":
                    cat = input("Categoria a buscar: ").strip().lower()
                    hay = False
                    for p in stock:
                        if cat in p["categoria"].lower():
                            mostrar_item(p)
                            hay = True
                    if not hay:
                        print(f"{Fore.YELLOW}No hay productos en esa categoria.")

                else:
                    print(f"{Fore.RED}Opcion de busqueda invalida.")

        # 6. Reporte de stock bajo o igual a un limite
        elif op == "6":
            if not stock:
                print(f"{Fore.YELLOW}No hay productos cargados.")
            else:
                lim_txt = input("Mostrar productos con cantidad <= a: ").strip()
                if lim_txt.isdigit():
                    limite = int(lim_txt)
                    hay = False
                    for p in stock:
                        if p["cantidad"] <= limite:
                            mostrar_item(p)
                            hay = True
                    if not hay:
                        print(f"{Fore.GREEN}Ningun producto tiene {limite} unidades o menos.")
                else:
                    print(f"{Fore.RED}Ingresá un numero entero valido.")

        # 7. Salir
        elif op == "7":
            print(f"\n{Fore.GREEN}Chau, hasta la proxima!")
            sigue_abierto = False

        else:
            print(f"{Fore.RED}Elegi un numero del 1 al 7.")


if __name__ == "__main__":
    main()