numero1 = float(input("Ingrese el primer numero: "))
numero2 = float(input("Ingrese el segundo numero: "))

print("1. Sumar")
print("2. Restar")
print("3. Multiplicar")
print("4. Dividir")

opcion = input("Seleccione una operacion: ")

if opcion == "1":
    resultado = numero1 + numero2
    print("Resultado:", resultado)

elif opcion == "2":
    resultado = numero1 - numero2
    print("Resultado:", resultado)

elif opcion == "3":
    resultado = numero1 * numero2
    print("Resultado:", resultado)

elif opcion == "4":
    if numero2 != 0:
        resultado = numero1 / numero2
        print("Resultado:", resultado)
    else:
        print("No se puede dividir entre cero")

else:
    print("Opcion incorrecta")
    