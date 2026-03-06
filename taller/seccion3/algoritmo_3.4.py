print("=====================================")
print("Tabla de Multiplicar Interactiva")
print("Creado por Samuel Salazar Nanclares")
print("=====================================\n")

while True:
    while True:
        try:
            numero = int(input("Ingresa un número para ver su tabla: ").strip())
            break
        except ValueError:
            print("Valor no válido, intenta de nuevo.")

    print(f"\nTabla del {numero}:")
    for i in range(1, 11):
        print(f"  {numero} x {i} = {numero * i}")

    continuar = input("\n¿Deseas ver otra tabla? (S/N): ").strip().upper()
    if continuar != "S":
        print("¡Hasta luego!")
        break