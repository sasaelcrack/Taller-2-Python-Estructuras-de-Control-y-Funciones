print("=====================================")
print("Sistema de Gestión de Biblioteca")
print("Creado por Samuel Salazar Nanclares")
print("=====================================\n")

biblioteca = []
contador_id = 1

def agregar_libro():
    global contador_id
    titulo = input("Título del libro: ").strip()
    if titulo == "":
        print("El título no puede estar vacío.")
        return
    autor = input("Autor: ").strip()
    if autor == "":
        print("El autor no puede estar vacío.")
        return
    while True:
        try:
            anio = int(input("Año de publicación: ").strip())
            if anio <= 1900:
                print("El año debe ser mayor a 1900.")
            else:
                break
        except ValueError:
            print("Valor no válido, intenta de nuevo.")
    libro = {
        "id": contador_id,
        "titulo": titulo,
        "autor": autor,
        "anio": anio,
        "disponible": True
    }
    biblioteca.append(libro)
    contador_id += 1
    print(f"Libro '{titulo}' agregado correctamente.")

def mostrar_libros():
    if len(biblioteca) == 0:
        print("No hay libros registrados.")
        return
    print(f"\nLibros registrados ({len(biblioteca)}):")
    print("-" * 60)
    for libro in biblioteca:
        estado = "Disponible" if libro["disponible"] else "Prestado"
        print(f"ID: {libro['id']} - '{libro['titulo']}' ({libro['autor']}, {libro['anio']}) [{estado}]")
    print("-" * 60)

def buscar_libro():
    if len(biblioteca) == 0:
        print("No hay libros registrados.")
        return
    criterio = input("Ingresa título o autor a buscar: ").strip().lower()
    encontrados = []
    for libro in biblioteca:
        if criterio in libro["titulo"].lower() or criterio in libro["autor"].lower():
            encontrados.append(libro)
    if len(encontrados) == 0:
        print("No se encontraron coincidencias.")
    else:
        print(f"\nSe encontraron {len(encontrados)} resultado(s):")
        print("-" * 60)
        for libro in encontrados:
            estado = "Disponible" if libro["disponible"] else "Prestado"
            print(f"ID: {libro['id']} - '{libro['titulo']}' ({libro['autor']}, {libro['anio']}) [{estado}]")
        print("-" * 60)

def prestar_libro():
    if len(biblioteca) == 0:
        print("No hay libros registrados.")
        return
    while True:
        try:
            id_libro = int(input("Ingresa el ID del libro a prestar: ").strip())
            break
        except ValueError:
            print("Valor no válido, intenta de nuevo.")
    for libro in biblioteca:
        if libro["id"] == id_libro:
            if libro["disponible"]:
                libro["disponible"] = False
                print(f"Libro '{libro['titulo']}' prestado correctamente.")
            else:
                print(f"El libro '{libro['titulo']}' ya está prestado.")
            return
    print(f"No se encontró ningún libro con ID {id_libro}.")

def devolver_libro():
    if len(biblioteca) == 0:
        print("No hay libros registrados.")
        return
    while True:
        try:
            id_libro = int(input("Ingresa el ID del libro a devolver: ").strip())
            break
        except ValueError:
            print("Valor no válido, intenta de nuevo.")
    for libro in biblioteca:
        if libro["id"] == id_libro:
            if not libro["disponible"]:
                libro["disponible"] = True
                print(f"Libro '{libro['titulo']}' devuelto correctamente.")
            else:
                print(f"El libro '{libro['titulo']}' no estaba prestado.")
            return
    print(f"No se encontró ningún libro con ID {id_libro}.")

def eliminar_libro():
    if len(biblioteca) == 0:
        print("No hay libros registrados.")
        return
    while True:
        try:
            id_libro = int(input("Ingresa el ID del libro a eliminar: ").strip())
            break
        except ValueError:
            print("Valor no válido, intenta de nuevo.")
    for libro in biblioteca:
        if libro["id"] == id_libro:
            if not libro["disponible"]:
                print(f"No se puede eliminar '{libro['titulo']}' porque está prestado.")
            else:
                biblioteca.remove(libro)
                print(f"Libro '{libro['titulo']}' eliminado correctamente.")
            return
    print(f"No se encontró ningún libro con ID {id_libro}.")

def libros_por_autor():
    if len(biblioteca) == 0:
        print("No hay libros registrados.")
        return
    autor = input("Ingresa el nombre del autor: ").strip().lower()
    encontrados = []
    for libro in biblioteca:
        if autor in libro["autor"].lower():
            encontrados.append(libro)
    if len(encontrados) == 0:
        print("No se encontraron libros de ese autor.")
    else:
        print(f"\nLibros de '{autor}':")
        print("-" * 60)
        for libro in encontrados:
            estado = "Disponible" if libro["disponible"] else "Prestado"
            print(f"ID: {libro['id']} - '{libro['titulo']}' ({libro['anio']}) [{estado}]")
        print("-" * 60)

def estadisticas():
    total = len(biblioteca)
    disponibles = 0
    prestados = 0
    for libro in biblioteca:
        if libro["disponible"]:
            disponibles += 1
        else:
            prestados += 1
    print(f"\nEstadísticas de la biblioteca:")
    print("-" * 40)
    print(f"  Total de libros:      {total}")
    print(f"  Libros disponibles:   {disponibles}")
    print(f"  Libros prestados:     {prestados}")
    print("-" * 40)

def exportar_a_txt():
    if len(biblioteca) == 0:
        print("No hay libros para exportar.")
        return
    with open("biblioteca.txt", "w", encoding="utf-8") as archivo:
        archivo.write("======================================\n")
        archivo.write("   Sistema de Gestión de Biblioteca\n")
        archivo.write("======================================\n\n")
        for libro in biblioteca:
            estado = "Disponible" if libro["disponible"] else "Prestado"
            archivo.write(f"ID: {libro['id']} - '{libro['titulo']}' ({libro['autor']}, {libro['anio']}) [{estado}]\n")
    print("Biblioteca exportada correctamente a 'biblioteca.txt'.")

def menu_principal():
    while True:
        print("\n¿Qué deseas hacer?")
        print("  1. Agregar libro")
        print("  2. Mostrar todos los libros")
        print("  3. Buscar libro")
        print("  4. Prestar libro")
        print("  5. Devolver libro")
        print("  6. Eliminar libro")
        print("  7. Libros por autor")
        print("  8. Estadísticas")
        print("  9. Exportar a TXT")
        print("  10. Salir")

        opcion = input("\nSelecciona una opción (1-10): ").strip()

        if opcion == "1":
            agregar_libro()
        elif opcion == "2":
            mostrar_libros()
        elif opcion == "3":
            buscar_libro()
        elif opcion == "4":
            prestar_libro()
        elif opcion == "5":
            devolver_libro()
        elif opcion == "6":
            eliminar_libro()
        elif opcion == "7":
            libros_por_autor()
        elif opcion == "8":
            estadisticas()
        elif opcion == "9":
            exportar_a_txt()
        elif opcion == "10":
            print("¡Hasta luego!")
            break
        else:
            print("Opción no válida, elige entre 1 y 10")

menu_principal()