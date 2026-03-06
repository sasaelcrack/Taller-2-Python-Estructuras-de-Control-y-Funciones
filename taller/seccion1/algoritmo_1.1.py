print("=====================================")
print("Registro de Usuario")
print("Creado por Samuel salazar nanclares")
print("=====================================\n")

nombre = input("Ingresa tu nombre: ").strip().capitalize()

while True:
    try:
        edad = int(input("Ingresa tu edad: ").strip())
        if edad <= 0:
            print("La edad debe ser un número positivo, intenta de nuevo.")
        else:
            break
    except ValueError:
        print("Eso no es un número válido, intenta de nuevo.")

ciudad = input("Ingresa tu ciudad: ").strip().capitalize()

print(f"\nHola {nombre}, tienes {edad} años y vives en {ciudad}.")