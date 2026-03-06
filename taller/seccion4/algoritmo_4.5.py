print("=====================================")
print("Comparador Avanzado de Listas")
print("Creado por Samuel Salazar Nanclares")
print("=====================================\n")

while True:
    entrada1 = input("Ingresa los números de la primera lista separados por comas: ").strip()
    if entrada1 == "":
        print("No ingresaste ningún número, intenta de nuevo.")
        continue
    try:
        lista1 = [float(n.strip()) for n in entrada1.split(",")]
        break
    except ValueError:
        print("Uno o más valores no son válidos, intenta de nuevo.")

while True:
    entrada2 = input("Ingresa los números de la segunda lista separados por comas: ").strip()
    if entrada2 == "":
        print("No ingresaste ningún número, intenta de nuevo.")
        continue
    try:
        lista2 = [float(n.strip()) for n in entrada2.split(",")]
        break
    except ValueError:
        print("Uno o más valores no son válidos, intenta de nuevo.")

comunes = []
unicos_lista1 = []
unicos_lista2 = []

for numero in lista1:
    encontrado = False
    for numero2 in lista2:
        if numero == numero2:
            encontrado = True
            break
    if encontrado:
        ya_en_comunes = False
        for c in comunes:
            if c == numero:
                ya_en_comunes = True
                break
        if not ya_en_comunes:
            comunes.append(numero)
    else:
        unicos_lista1.append(numero)

for numero in lista2:
    encontrado = False
    for numero1 in lista1:
        if numero == numero1:
            encontrado = True
            break
    if not encontrado:
        unicos_lista2.append(numero)

print(f"\nLista 1:              {lista1}")
print(f"Lista 2:              {lista2}")
print(f"Comunes:              {comunes}")
print(f"Únicos de lista 1:    {unicos_lista1}")
print(f"Únicos de lista 2:    {unicos_lista2}")