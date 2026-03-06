print("=====================================")
print("Validador de Contraseña Segura")
print("Creado por Samuel Salazar Nanclares")
print("=====================================\n")

contrasena = input("Ingresa tu contraseña: ").strip()

errores = []

if len(contrasena) < 8:
    errores.append("- Debe tener mínimo 8 caracteres")

tiene_mayuscula = False
for c in contrasena:
    if c.isupper():
        tiene_mayuscula = True
        break
if not tiene_mayuscula:
    errores.append("- Debe tener al menos una letra mayúscula")

tiene_numero = False
for c in contrasena:
    if c.isdigit():
        tiene_numero = True
        break
if not tiene_numero:
    errores.append("- Debe tener al menos un número")

especiales = "!@#$%^&*"
tiene_especial = False
for c in contrasena:
    if c in especiales:
        tiene_especial = True
        break
if not tiene_especial:
    errores.append("- Debe tener al menos un carácter especial (!@#$%^&*)")

if len(errores) == 0:
    print("Contraseña segura ✓")
else:
    print("Contraseña inválida. Criterios no cumplidos:")
    for error in errores:
        print(error)