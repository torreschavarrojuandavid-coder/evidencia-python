palabra = input("Palabra: ")

contador = 0

for letra in palabra:
    if letra == "a" or letra == "e" or letra == "i" or letra == "o" or letra == "u":
        contador = contador + 1
    elif letra == "A" or letra == "E" or letra == "I" or letra == "O" or letra == "U":
        contador = contador + 1

print("La palabra contiene", contador, "vocales.")