print("=====================================")
print("Calculadora con Menú Mejorado")
print("Creado por Samuel Salazar Nanclares")
print("=====================================\n")

while True:
    print("\n¿Qué operación deseas realizar?")
    print("  1. Suma")
    print("  2. Resta")
    print("  3. Multiplicación")
    print("  4. División")
    print("  5. Salir")

    opcion = input("\nSelecciona una opción (1-5): ").strip()

    if opcion == "5":
        print("Saliendo de la calculadora... ¡Hasta luego!")
        break
    elif opcion in ["1", "2", "3", "4"]:
        while True:
            try:
                num1 = float(input("Ingresa el primer número: ").strip())
                break
            except ValueError:
                print("Número no válido, intenta de nuevo.")
        while True:
            try:
                num2 = float(input("Ingresa el segundo número: ").strip())
                break
            except ValueError:
                print("Número no válido, intenta de nuevo.")

        if opcion == "1":
            print(f"\nResultado: {num1} + {num2} = {num1 + num2}")
        elif opcion == "2":
            print(f"\nResultado: {num1} - {num2} = {num1 - num2}")
        elif opcion == "3":
            print(f"\nResultado: {num1} * {num2} = {num1 * num2}")
        elif opcion == "4":
            if num2 == 0:
                print("\nError: no se puede dividir entre cero.")
            else:
                print(f"\nResultado: {num1} / {num2} = {num1 / num2:.2f}")
    else:
        print("Opción no válida, elige entre 1 y 5")