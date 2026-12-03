numeros = []

cantidad = int(input("Cantidad de numeros: "))

for i in range(cantidad):
    numero = int(input("Numero: "))
    numeros.append(numero)

for i in range(cantidad):
    for j in range(i + 1, cantidad):
        if numeros[i] > numeros[j]:
            auxiliar = numeros[i]
            numeros[i] = numeros[j]
            numeros[j] = auxiliar

print("Lista ordenada:")

for i in numeros:
    print(i)