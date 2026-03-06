print("=====================================")
print("Directorio de Contactos")
print("Creado por Samuel Salazar Nanclares")
print("=====================================\n")

contactos = {}

while True:
    print("\n¿Qué deseas hacer?")
    print("  1. Agregar contacto")
    print("  2. Buscar contacto")
    print("  3. Eliminar contacto")
    print("  4. Ver todos los contactos")
    print("  5. Salir")

    opcion = input("\nSelecciona una opción (1-5): ").strip()

    if opcion == "1":
        nombre = input("Nombre del contacto: ").strip().capitalize()
        if nombre == "":
            print("El nombre no puede estar vacío.")
        elif nombre in contactos:
            print(f"'{nombre}' ya existe en el directorio.")
            reemplazar = input("¿Deseas actualizar su número? (S/N): ").strip().upper()
            if reemplazar == "S":
                telefono = input("Nuevo número telefónico: ").strip()
                contactos[nombre] = telefono
                print(f"Número de '{nombre}' actualizado correctamente.")
        else:
            telefono = input("Número telefónico: ").strip()
            if telefono == "":
                print("El número no puede estar vacío.")
            else:
                contactos[nombre] = telefono
                print(f"'{nombre}' agregado correctamente.")

    elif opcion == "2":
        if len(contactos) == 0:
            print("El directorio está vacío.")
        else:
            nombre = input("Nombre a buscar: ").strip().capitalize()
            if nombre in contactos:
                print(f"\nContacto encontrado:")
                print(f"  Nombre:   {nombre}")
                print(f"  Teléfono: {contactos[nombre]}")
            else:
                print(f"'{nombre}' no está en el directorio.")

    elif opcion == "3":
        if len(contactos) == 0:
            print("El directorio está vacío.")
        else:
            nombre = input("Nombre a eliminar: ").strip().capitalize()
            if nombre in contactos:
                confirmar = input(f"¿Seguro que deseas eliminar a '{nombre}'? (S/N): ").strip().upper()
                if confirmar == "S":
                    del contactos[nombre]
                    print(f"'{nombre}' eliminado correctamente.")
                else:
                    print("Eliminación cancelada.")
            else:
                print(f"'{nombre}' no está en el directorio.")

    elif opcion == "4":
        if len(contactos) == 0:
            print("El directorio está vacío.")
        else:
            print(f"\nContactos registrados ({len(contactos)}):")
            for i, (nombre, telefono) in enumerate(contactos.items(), 1):
                print(f"  {i}. {nombre:15} {telefono}")

    elif opcion == "5":
        print(f"\nContactos guardados: {len(contactos)}")
        print("¡Hasta luego!")
        break

    else:
        print("Opción no válida, elige entre 1 y 5")