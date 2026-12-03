numeros = []

cantidad = int(input("Cantidad de numeros: "))

for i in range(cantidad):
    numero = int(input("Numero: "))
    numeros.append(numero)

buscar = int(input("Numero a buscar: "))

encontrado = False

for i in range(cantidad):
    if numeros[i] == buscar:
        print("El numero", buscar, "se encuentra en la posicion", i)
        encontrado = True

if encontrado == False:
    print("El numero no se encuentra en la lista")