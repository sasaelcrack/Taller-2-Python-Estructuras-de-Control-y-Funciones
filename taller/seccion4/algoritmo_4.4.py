print("=====================================")
print("Analizador Estadístico")
print("Creado por Samuel Salazar Nanclares")
print("=====================================\n")

while True:
    entrada = input("Ingresa números separados por comas: ").strip()
    if entrada == "":
        print("No ingresaste ningún número, intenta de nuevo.")
        continue
    try:
        numeros = [float(n.strip()) for n in entrada.split(",")]
        if len(numeros) == 0:
            print("La lista no puede estar vacía.")
        else:
            break
    except ValueError:
        print("Uno o más valores no son válidos, intenta de nuevo.")

maximo = numeros[0]
minimo = numeros[0]
suma = 0

for numero in numeros:
    if numero > maximo:
        maximo = numero
    if numero < minimo:
        minimo = numero
    suma += numero

promedio = suma / len(numeros)

print(f"\nResultados:")
print(f"  Números ingresados: {numeros}")
print(f"  Máximo:   {maximo}")
print(f"  Mínimo:   {minimo}")
print(f"  Suma:     {suma}")
print(f"  Promedio: {promedio:.2f}")