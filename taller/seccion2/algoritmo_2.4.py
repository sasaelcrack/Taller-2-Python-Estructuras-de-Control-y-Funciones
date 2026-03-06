print("=====================================")
print("Sistema de Calificaciones con Letras")
print("Creado por Samuel Salazar Nanclares")
print("=====================================\n")

while True:
    try:
        nota = float(input("Ingresa la nota (0-100): ").strip())
        if nota < 0 or nota > 100:
            print("La nota debe estar entre 0 y 100, intenta de nuevo.")
        else:
            break
    except ValueError:
        print("Valor no válido, intenta de nuevo.")

if nota >= 90:
    letra = "A"
elif nota >= 80:
    letra = "B"
elif nota >= 70:
    letra = "C"
elif nota >= 60:
    letra = "D"
else:
    letra = "F"

print(f"\nNota: {nota}")
print(f"Calificación: {letra}")