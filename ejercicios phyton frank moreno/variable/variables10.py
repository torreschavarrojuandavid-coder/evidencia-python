pesos = float(input("Pesos colombianos: "))

dolares = pesos / 4000
euros = pesos / 4600

print("Pesos colombianos: $", pesos)
print("Dolares: $", round(dolares, 2), "USD")
print("Euros: €", round(euros, 2), "EUR")