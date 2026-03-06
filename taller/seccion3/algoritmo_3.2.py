print("=====================================")
print("Acumulador Numérico")
print("Creado por Samuel Salazar Nanclares")
print("=====================================\n")

suma = 0

print("Ingresa números para sumar. Escribe 0 para terminar.\n")

while True:
    try:
        numero = float(input("Ingresa un número: ").strip())
        if numero == 0:
            break
        suma += numero
    except ValueError:
        print("Valor no válido, intenta de nuevo.")

print(f"\nLa suma total es: {suma}")