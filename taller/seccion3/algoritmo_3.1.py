print("=====================================")
print("Generador de Números Pares")
print("Creado por Samuel Salazar Nanclares")
print("=====================================\n")

while True:
    try:
        n = int(input("Ingresa un número N: ").strip())
        if n <= 0:
            print("El número debe ser positivo, intenta de nuevo.")
        else:
            break
    except ValueError:
        print("Valor no válido, intenta de nuevo.")

print(f"\nNúmeros pares del 1 al {n}:")
for i in range(1, n + 1):
    if i % 2 == 0:
        print(i)