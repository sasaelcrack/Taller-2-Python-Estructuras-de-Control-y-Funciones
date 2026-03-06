print("=====================================")
print("Menú de Opciones Básico")
print("Creado por Samuel Salazar Nanclares")
print("=====================================\n")

while True:
    print("\n¿Qué deseas hacer?")
    print("  1. Saludar")
    print("  2. Despedirse")
    print("  3. Salir")

    opcion = input("\nSelecciona una opción (1-3): ").strip()

    if opcion == "1":
        nombre = input("¿Cómo te llamas? ").strip().capitalize()
        print(f"¡Hola {nombre}, bienvenido!")
    elif opcion == "2":
        nombre = input("¿Cómo te llamas? ").strip().capitalize()
        print(f"¡Hasta luego {nombre}, que te vaya bien!")
    elif opcion == "3":
        print("Saliendo del programa... ¡Adiós!")
        break
    else:
        print("Opción no válida, elige entre 1 y 3")