edad = int(input("Ingrese su edad: "))

if edad >= 0 and edad <= 12:
    print("Clasificacion: Niño")

elif edad >= 13 and edad <= 17:
    print("Clasificacion: Adolescente")

elif edad >= 18 and edad <= 59:
    print("Clasificacion: Adulto")

elif edad >= 60:
    print("Clasificacion: Adulto mayor")

else:
    print("Edad no valida")
    