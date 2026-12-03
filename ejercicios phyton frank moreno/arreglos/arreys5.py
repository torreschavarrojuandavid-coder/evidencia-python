palabras = []

cantidad = int(input("Cantidad de palabras: "))

for i in range(cantidad):
    palabra = input("Palabra: ")
    palabras.append(palabra)

print("Lista invertida:")

for i in range(cantidad - 1, -1, -1):
    print(palabras[i])