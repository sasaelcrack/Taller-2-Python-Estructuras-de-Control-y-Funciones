print("=====================================")
print("Factorial Recursivo")
print("Creado por Samuel Salazar Nanclares")
print("=====================================\n")

def factorial(n):
    if n < 0:
        return None
    elif n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

while True:
    try:
        n = int(input("Ingresa un número entero: ").strip())
        break
    except ValueError:
        print("Valor no válido, intenta de nuevo.")

resultado = factorial(n)

if resultado is None:
    print("El factorial no está definido para números negativos.")
else:
    print(f"\nEl factorial de {n} es: {resultado}")