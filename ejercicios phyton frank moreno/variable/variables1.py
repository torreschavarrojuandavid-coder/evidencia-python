nombre = input("Nombre: ")
horas = int(input("Horas trabajadas: "))
valor = int(input("Valor por hora: "))

salario = horas * valor

print("Empleado:", nombre)
print("Horas trabajadas:", horas)
print("Valor por hora: $", valor)
print("Salario total: $", salario)