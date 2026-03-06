print("=====================================")
print("Validación de Correo Electrónico")
print("Creado por Samuel Salazar Nanclares")
print("=====================================\n")

correo = input("Ingresa tu correo electrónico: ").strip()

if "@" not in correo:
    print("Correo inválido: falta el símbolo '@'")
elif "." not in correo:
    print("Correo inválido: falta el punto '.'")
elif correo.index("@") == 0:
    print("Correo inválido: el '@' no puede estar al inicio")
elif correo.index("@") == len(correo) - 1:
    print("Correo inválido: el '@' no puede estar al final")
elif correo.index(".") < correo.index("@"):
    print("Correo inválido: el '.' debe ir después del '@'")
elif correo[-1] == ".":
    print("Correo inválido: el '.' no puede estar al final")
else:
    print(f"Correo '{correo}' válido")