print("=====================================")
print("Simulador de Descuentos por Categoría")
print("Creado por Samuel Salazar Nanclares")
print("=====================================\n")

while True:
    try:
        precio = float(input("Ingresa el precio del producto: ").strip())
        if precio < 0:
            print("El precio no puede ser negativo, intenta de nuevo.")
        else:
            break
    except ValueError:
        print("Valor no válido, intenta de nuevo.")

categoria = input("Ingresa la categoría (A, B, C): ").strip().upper()

if categoria == "A":
    descuento = 0.20
elif categoria == "B":
    descuento = 0.15
elif categoria == "C":
    descuento = 0.10
else:
    descuento = 0
    print("Categoría no reconocida, no se aplica descuento.")

ahorro = precio * descuento
total = precio - ahorro

print(f"\nPrecio original: ${precio:.2f}")
print(f"Descuento aplicado: {int(descuento * 100)}%")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Total a pagar: ${total:.2f}")