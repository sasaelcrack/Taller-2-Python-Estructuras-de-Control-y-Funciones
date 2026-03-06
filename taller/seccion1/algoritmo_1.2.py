print("=====================================")
print("Calculadora Básica")
print("Creado por Samuel Salazar Nanclares")
print("=====================================\n")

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

operacion = input("Ingresa la operación (+, -, *, /): ").strip()

if operacion == "+":
    resultado = num1 + num2
    print(f"\nResultado: {num1} + {num2} = {resultado}")
elif operacion == "-":
    resultado = num1 - num2
    print(f"\nResultado: {num1} - {num2} = {resultado}")
elif operacion == "*":
    resultado = num1 * num2
    print(f"\nResultado: {num1} * {num2} = {resultado}")
elif operacion == "/":
    if num2 == 0:
        print("\nError: no se puede dividir entre cero.")
    else:
        resultado = num1 / num2
        print(f"\nResultado: {num1} / {num2} = {resultado}")
else:
    print("\nOperación no válida. Usa +, -, * o /")