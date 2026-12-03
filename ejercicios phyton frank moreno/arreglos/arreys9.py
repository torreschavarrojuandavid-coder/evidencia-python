numeros = []

cantidad = int(input("Cantidad de numeros: "))

for i in range(cantidad):
    numero = int(input("Numero: "))
    numeros.append(numero)

mayor = numeros[0]
segundo = numeros[0]

for i in numeros:
    if i > mayor:
        segundo = mayor
        mayor = i
    elif i > segundo and i != mayor:
        segundo = i

print("El segundo numero mayor es:", segundo)