print("=====================================")
print("Detector de Palíndromos")
print("Creado por Samuel Salazar Nanclares")
print("=====================================\n")

def es_palindromo(texto):
    caracteres = ""
    for c in texto.lower():
        if c.isalnum():
            caracteres += c
    return caracteres == caracteres[::-1]

while True:
    texto = input("Ingresa un texto: ").strip()
    if texto == "":
        print("El texto no puede estar vacío, intenta de nuevo.")
    else:
        break

if es_palindromo(texto):
    print(f"\n'{texto}' ES un palíndromo ✓")
else:
    print(f"\n'{texto}' NO es un palíndromo ✗")