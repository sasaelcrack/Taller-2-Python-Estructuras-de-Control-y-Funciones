print("=====================================")
print("Gestor de Inventario")
print("Creado por Samuel Salazar Nanclares")
print("=====================================\n")

inventario = [
    {"nombre": "Manzana", "precio": 1500, "stock": 50},
    {"nombre": "Leche", "precio": 3200, "stock": 30},
    {"nombre": "Pan", "precio": 2000, "stock": 20}
]

while True:
    print("\n¿Qué deseas hacer?")
    print("  1. Ver inventario")
    print("  2. Agregar producto")
    print("  3. Actualizar precio")
    print("  4. Salir")

    opcion = input("\nSelecciona una opción (1-4): ").strip()

    if opcion == "1":
        if len(inventario) == 0:
            print("El inventario está vacío.")
        else:
            print(f"\n{'#':<5} {'Nombre':<15} {'Precio':<12} {'Stock'}")
            print("-" * 40)
            for i, producto in enumerate(inventario, 1):
                print(f"  {i:<4} {producto['nombre']:<15} ${producto['precio']:<11} {producto['stock']} unidades")

    elif opcion == "2":
        nombre = input("Nombre del producto: ").strip().capitalize()
        if nombre == "":
            print("El nombre no puede estar vacío.")
        else:
            while True:
                try:
                    precio = float(input("Precio: ").strip())
                    if precio < 0:
                        print("El precio no puede ser negativo.")
                    else:
                        break
                except ValueError:
                    print("Valor no válido, intenta de nuevo.")
            while True:
                try:
                    stock = int(input("Stock: ").strip())
                    if stock < 0:
                        print("El stock no puede ser negativo.")
                    else:
                        break
                except ValueError:
                    print("Valor no válido, intenta de nuevo.")
            inventario.append({"nombre": nombre, "precio": precio, "stock": stock})
            print(f"'{nombre}' agregado correctamente.")

    elif opcion == "3":
        if len(inventario) == 0:
            print("El inventario está vacío.")
        else:
            nombre = input("Nombre del producto a actualizar: ").strip().capitalize()
            encontrado = False
            for producto in inventario:
                if producto["nombre"] == nombre:
                    encontrado = True
                    while True:
                        try:
                            nuevo_precio = float(input(f"Nuevo precio para '{nombre}': ").strip())
                            if nuevo_precio < 0:
                                print("El precio no puede ser negativo.")
                            else:
                                break
                        except ValueError:
                            print("Valor no válido, intenta de nuevo.")
                    producto["precio"] = nuevo_precio
                    print(f"Precio de '{nombre}' actualizado a ${nuevo_precio}.")
                    break
            if not encontrado:
                print(f"'{nombre}' no está en el inventario.")

    elif opcion == "4":
        print("¡Hasta luego!")
        break

    else:
        print("Opción no válida, elige entre 1 y 4")