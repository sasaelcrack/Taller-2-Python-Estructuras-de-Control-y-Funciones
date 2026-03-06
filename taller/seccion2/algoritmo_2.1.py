print("=====================================")
print("Clasificación de Edades")
print("Creado por Samuel Salazar Nanclares")
print("=====================================\n")

while True:
    try:
        edad = int(input("Ingresa tu edad: ").strip())
        if edad < 0:
            print("La edad no puede ser negativa, intenta de nuevo.")
        else:
            break
    except ValueError:
        print("Valor no válido, intenta de nuevo.")

if edad <= 12:
    print(f"Con {edad} años eres un niño.")
elif edad <= 17:
    print(f"Con {edad} años eres un adolescente.")
elif edad <= 64:
    print(f"Con {edad} años eres un adulto.")
else:
    print(f"Con {edad} años eres un adulto mayor.")