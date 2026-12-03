numero = int(input("Numero: "))

factorial = 1

for i in range(1, numero + 1):
    factorial = factorial * i

print("El factorial de", numero, "es:", factorial)