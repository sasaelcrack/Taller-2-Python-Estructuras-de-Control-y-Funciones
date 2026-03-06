print("=====================================")
print("Eliminador de Duplicados en Lista")
print("Creado por Samuel Salazar Nanclares")
print("=====================================\n")

numeros = []

print("Ingresa 10 números:\n")

for i in range(1, 11):
    while True:
        try:
            numero = float(input(f"Número {i}: ").strip())
            numeros.append(numero)
            break
        except ValueError:
            print("Valor no válido, intenta de nuevo.")

sin_duplicados = []

for numero in numeros:
    encontrado = False
    for unico in sin_duplicados:
        if numero == unico:
            encontrado = True
            break
    if not encontrado:
        sin_duplicados.append(numero)

print(f"\nLista original:        {numeros}")
print(f"Lista sin duplicados:  {sin_duplicados}")