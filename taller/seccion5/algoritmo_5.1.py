print("=====================================")
print("Generador de Saludos Personalizados")
print("Creado por Samuel Salazar Nanclares")
print("=====================================\n")

def saludar(nombre, hora):
    if 5 <= hora <= 12:
        saludo = "Buenos días"
    elif 13 <= hora <= 19:
        saludo = "Buenas tardes"
    else:
        saludo = "Buenas noches"
    print(f"{saludo}, {nombre}!")

nombre = input("Ingresa tu nombre: ").strip().capitalize()

while True:
    try:
        hora = int(input("Ingresa la hora actual (0-23): ").strip())
        if hora < 0 or hora > 23:
            print("La hora debe estar entre 0 y 23, intenta de nuevo.")
        else:
            break
    except ValueError:
        print("Valor no válido, intenta de nuevo.")

saludar(nombre, hora)