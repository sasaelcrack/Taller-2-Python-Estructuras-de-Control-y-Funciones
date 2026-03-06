print("=====================================")
print("Búsqueda en Lista de Nombres")
print("Creado por Samuel Salazar Nanclares")
print("=====================================\n")

nombres = ["Samuel", "Simón", "Laura", "Andrés", "Valentina", "Camila", "Diego", "Juliana", "Carlos", "Sofía"]

print("Lista de nombres disponibles:")
for i, nombre in enumerate(nombres, 1):
    print(f"  {i}. {nombre}")

buscar = input("\nIngresa el nombre a buscar: ").strip().capitalize()

if buscar in nombres:
    posicion = nombres.index(buscar) + 1
    print(f"\n'{buscar}' encontrado en la posición {posicion} de la lista.")
else:
    print(f"\n'{buscar}' no está en la lista.")