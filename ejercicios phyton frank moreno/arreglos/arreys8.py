lista1 = []
lista2 = []
lista3 = []

cantidad = int(input("Cantidad de elementos: "))

print("Lista 1:")

for i in range(cantidad):
    numero = int(input("Numero: "))
    lista1.append(numero)

print("Lista 2:")

for i in range(cantidad):
    numero = int(input("Numero: "))
    lista2.append(numero)

for i in lista1:
    lista3.append(i)

for i in lista2:
    lista3.append(i)

print("Lista combinada:")

for i in lista3:
    print(i)