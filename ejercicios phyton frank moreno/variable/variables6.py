segundos = int(input("Segundos: "))

horas = segundos // 3600
minutos = (segundos % 3600) // 60
restantes = segundos % 60

print(segundos, "segundos equivalen a:")
print(horas, "hora(s)")
print(minutos, "minuto(s)")
print(restantes, "segundo(s)")