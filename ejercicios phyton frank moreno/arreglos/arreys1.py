numeros = []

cantidad = int(input("Cantidad de numeros: "))

for i in range(cantidad):
    numero = int(input("Numero: "))
    numeros.append(numero)

mayor = numeros[0]
menor = numeros[0]

for i in numeros:
    if i > mayor:
        mayor = i
    if i < menor:
        menor = i

print("Mayor:", mayor)
print("Menor:", menor)