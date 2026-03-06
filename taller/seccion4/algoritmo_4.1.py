print("=====================================")
print("Lista de Compras")
print("Creado por Samuel Salazar Nanclares")
print("=====================================\n")

compras = []

while True:
    print("\n¿Qué deseas hacer?")
    print("  1. Agregar producto")
    print("  2. Eliminar producto")
    print("  3. Ver lista de compras")
    print("  4. Salir")

    opcion = input("\nSelecciona una opción (1-4): ").strip()

    if opcion == "1":
        producto = input("Ingresa el producto a agregar: ").strip().capitalize()
        if producto == "":
            print("El producto no puede estar vacío.")
        elif producto in compras:
            print(f"'{producto}' ya está en la lista.")
        else:
            compras.append(producto)
            print(f"'{producto}' agregado correctamente.")

    elif opcion == "2":
        if len(compras) == 0:
            print("La lista está vacía.")
        else:
            producto = input("Ingresa el producto a eliminar: ").strip().capitalize()
            if producto in compras:
                compras.remove(producto)
                print(f"'{producto}' eliminado correctamente.")
            else:
                print(f"'{producto}' no está en la lista.")

    elif opcion == "3":
        if len(compras) == 0:
            print("La lista está vacía.")
        else:
            print(f"\nLista de compras ({len(compras)} productos):")
            for i, producto in enumerate(compras, 1):
                print(f"  {i}. {producto}")

    elif opcion == "4":
        print("¡Hasta luego!")
        break

    else:
        print("Opción no válida, elige entre 1 y 4")