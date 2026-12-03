numeros = []
nueva_lista = []

cantidad = int(input("Cantidad de numeros: "))

for i in range(cantidad):
    numero = int(input("Numero: "))
    numeros.append(numero)

for i in numeros:
    if i not in nueva_lista:
        nueva_lista.append(i)

print("Lista sin elementos repetidos:")

for i in nueva_lista:
    print(i)