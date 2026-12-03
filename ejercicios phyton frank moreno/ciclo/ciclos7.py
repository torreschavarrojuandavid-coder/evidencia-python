numero = int(input("Numero: "))

suma = 0

for i in range(1, numero + 1):
    if i % 2 != 0:
        suma = suma + i

print("La suma de los numeros impares es:", suma)