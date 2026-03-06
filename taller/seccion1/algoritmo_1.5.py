print("=====================================")
print("Convertidor de Unidades")
print("Creado por Samuel Salazar Nanclares")
print("=====================================\n")

while True:
    print("\n¿Qué deseas convertir?")
    print("  1. Celsius → Fahrenheit")
    print("  2. Kilómetros → Millas")
    print("  3. Kilogramos → Libras")
    print("  4. Salir")

    opcion = input("\nSelecciona una opción (1-4): ").strip()

    if opcion == "1":
        while True:
            try:
                celsius = float(input("Ingresa la temperatura en Celsius: ").strip())
                break
            except ValueError:
                print("Valor no válido, intenta de nuevo.")
        fahrenheit = (celsius * 9/5) + 32
        print(f"{celsius} °C = {fahrenheit:.2f} °F")

    elif opcion == "2":
        while True:
            try:
                km = float(input("Ingresa la distancia en kilómetros: ").strip())
                break
            except ValueError:
                print("Valor no válido, intenta de nuevo.")
        millas = km * 0.621371
        print(f"{km} km = {millas:.2f} millas")

    elif opcion == "3":
        while True:
            try:
                kg = float(input("Ingresa el peso en kilogramos: ").strip())
                break
            except ValueError:
                print("Valor no válido, intenta de nuevo.")
        libras = kg * 2.20462
        print(f"{kg} kg = {libras:.2f} libras")

    elif opcion == "4":
        print("¡Hasta luego!")
        break

    else:
        print("Opción no válida, elige entre 1 y 4")