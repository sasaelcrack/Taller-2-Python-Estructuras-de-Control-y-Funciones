print("=====================================")
print("Refactorización Menú de Calculadora")
print("Creado por Samuel Salazar Nanclares")
print("=====================================\n")

def pedir_numeros():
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
    return num1, num2

def sumar(num1, num2):
    print(f"\nResultado: {num1} + {num2} = {num1 + num2}")

def restar(num1, num2):
    print(f"\nResultado: {num1} - {num2} = {num1 - num2}")

def multiplicar(num1, num2):
    print(f"\nResultado: {num1} * {num2} = {num1 * num2}")

def dividir(num1, num2):
    if num2 == 0:
        print("\nError: no se puede dividir entre cero.")
    else:
        print(f"\nResultado: {num1} / {num2} = {num1 / num2:.2f}")

while True:
    print("\n¿Qué operación deseas realizar?")
    print("  1. Suma")
    print("  2. Resta")
    print("  3. Multiplicación")
    print("  4. División")
    print("  5. Salir")

    opcion = input("\nSelecciona una opción (1-5): ").strip()

    if opcion == "5":
        print("¡Hasta luego!")
        break
    elif opcion in ["1", "2", "3", "4"]:
        num1, num2 = pedir_numeros()
        if opcion == "1":
            sumar(num1, num2)
        elif opcion == "2":
            restar(num1, num2)
        elif opcion == "3":
            multiplicar(num1, num2)
        elif opcion == "4":
            dividir(num1, num2)
    else:
        print("Opción no válida, elige entre 1 y 5")