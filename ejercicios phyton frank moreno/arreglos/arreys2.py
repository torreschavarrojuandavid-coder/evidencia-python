notas = []

cantidad = int(input("Cantidad de calificaciones: "))

suma = 0

for i in range(cantidad):
    nota = float(input("Calificacion: "))
    notas.append(nota)
    suma = suma + nota

promedio = suma / cantidad

print("Promedio:", promedio)