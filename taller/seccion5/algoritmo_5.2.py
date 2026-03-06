print("=====================================")
print("Calculadora de Promedios")
print("Creado por Samuel Salazar Nanclares")
print("=====================================\n")

def calcular_promedio(lista):
    if len(lista) == 0:
        return None
    suma = 0
    for numero in lista:
        suma += numero
    return suma / len(lista)

while True:
    entrada = input("Ingresa los números separados por comas: ").strip()
    if entrada == "":
        print("No ingresaste ningún número, intenta de nuevo.")
        continue
    try:
        numeros = [float(n.strip()) for n in entrada.split(",")]
        break
    except ValueError:
        print("Uno o más valores no son válidos, intenta de nuevo.")

resultado = calcular_promedio(numeros)

if resultado is None:
    print("La lista está vacía, no se puede calcular el promedio.")
else:
    print(f"\nNúmeros ingresados: {numeros}")
    print(f"Promedio: {resultado:.2f}")