numeros = []

cantidad = int(input("Cantidad de numeros: "))

pares = 0
impares = 0

for i in range(cantidad):
    numero = int(input("Numero: "))
    numeros.append(numero)

for i in numeros:
    if i % 2 == 0:
        pares = pares + 1
    else:
        impares = impares + 1

print("Pares:", pares)
print("Impares:", impares)