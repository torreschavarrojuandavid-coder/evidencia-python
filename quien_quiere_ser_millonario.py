import random
import time

saldo = 100000
aciertos = 0
errores = 0
partidas = 0
comodines_usados = [False, False, False, False, False]

# 10 preguntas principales
principales = [
    {"pregunta": "¿De qué color es el cielo despejado?",
     "opciones": ["A. Verde", "B. Azul", "C. Rojo", "D. Naranja"], "respuesta": "B"},
    {"pregunta": "¿Cuál es la capital de España?",
     "opciones": ["A. Madrid", "B. Barcelona", "C. Sevilla", "D. Valencia"], "respuesta": "A"},
    {"pregunta": "¿Quién escribió Cien años de soledad?",
     "opciones": ["A. Mario Vargas Llosa", "B. Gabriel García Márquez", "C. Isabel Allende", "D. Pablo Neruda"], "respuesta": "B"},
    {"pregunta": "¿Qué gas necesitamos para respirar?",
     "opciones": ["A. Oxígeno", "B. Nitrógeno", "C. Hidrógeno", "D. Dióxido de carbono"], "respuesta": "A"},
    {"pregunta": "¿En qué año llegó el hombre a la Luna?",
     "opciones": ["A. 1965", "B. 1969", "C. 1971", "D. 1973"], "respuesta": "B"},
    {"pregunta": "¿Qué elemento tiene el símbolo Au?",
     "opciones": ["A. Plata", "B. Aluminio", "C. Oro", "D. Uranio"], "respuesta": "C"},
    {"pregunta": "¿Cuál es la capital de Nueva Zelanda?",
     "opciones": ["A. Auckland", "B. Wellington", "C. Christchurch", "D. Dunedin"], "respuesta": "B"},
    {"pregunta": "¿Qué filósofo dijo: Solo sé que no sé nada?",
     "opciones": ["A. Platón", "B. Sócrates", "C. Aristóteles", "D. Pitágoras"], "respuesta": "B"},
    {"pregunta": "¿Qué científico desarrolló las ecuaciones del electromagnetismo?",
     "opciones": ["A. Isaac Newton", "B. James Clerk Maxwell", "C. Nikola Tesla", "D. Albert Einstein"], "respuesta": "B"},
    {"pregunta": "¿Cuál es el satélite natural más grande de Saturno?",
     "opciones": ["A. Europa", "B. Titán", "C. Ganimedes", "D. Encélado"], "respuesta": "B"}
]

# 10 preguntas alternas para reemplazar las principales
alternas = [
    {"pregunta": "¿Cuántas patas tiene un perro?",
     "opciones": ["A. Dos", "B. Seis", "C. Cuatro", "D. Ocho"], "respuesta": "C"},
    {"pregunta": "¿Qué planeta es conocido como el planeta rojo?",
     "opciones": ["A. Marte", "B. Venus", "C. Saturno", "D. Júpiter"], "respuesta": "A"},
    {"pregunta": "¿Cuántos continentes hay según el modelo de siete continentes?",
     "opciones": ["A. 5", "B. 6", "C. 7", "D. 8"], "respuesta": "C"},
    {"pregunta": "¿Cuál es el número primo más bajo?",
     "opciones": ["A. 0", "B. 1", "C. 2", "D. 3"], "respuesta": "C"},
    {"pregunta": "¿Qué país tiene forma de bota?",
     "opciones": ["A. Grecia", "B. Italia", "C. Turquía", "D. Francia"], "respuesta": "B"},
    {"pregunta": "¿Quién pintó La noche estrellada?",
     "opciones": ["A. Monet", "B. Picasso", "C. Van Gogh", "D. Da Vinci"], "respuesta": "C"},
    {"pregunta": "¿Cuál es la raíz cuadrada de 144?",
     "opciones": ["A. 10", "B. 11", "C. 12", "D. 14"], "respuesta": "C"},
    {"pregunta": "¿En qué año comenzó la Primera Guerra Mundial?",
     "opciones": ["A. 1912", "B. 1914", "C. 1916", "D. 1918"], "respuesta": "B"},
    {"pregunta": "¿Cuál es el país con más lenguas oficiales reconocidas?",
     "opciones": ["A. Suiza", "B. Sudáfrica", "C. India", "D. Canadá"], "respuesta": "B"},
    {"pregunta": "¿Qué obra de Stravinski causó disturbios en su estreno en 1913?",
     "opciones": ["A. El lago de los cisnes", "B. La consagración de la primavera", "C. Carmen", "D. Rapsodia en azul"], "respuesta": "B"}
]


def linea():
    print("----------------------------------------")


def pausa():
    input("Presiona ENTER para continuar...")


def ver_saldo():
    linea()
    print("Tu saldo es:", saldo, "puntos")
    linea()
    pausa()


# Cambia una pregunta principal por su pregunta alterna desde el menu.
def cambiar_pregunta():
    print("\nCAMBIAR PREGUNTA DEL BANCO")
    print("Hay 10 preguntas principales y 10 alternas.")
    nivel = input("¿Qué nivel quieres cambiar? (1 al 10): ")

    if nivel.isdigit():
        nivel = int(nivel)

        if nivel >= 1 and nivel <= 10:
            posicion = nivel - 1
            print("\nPregunta principal:")
            print(principales[posicion]["pregunta"])
            print("\nPregunta alterna:")
            print(alternas[posicion]["pregunta"])
            confirmar = input("\n¿Quieres intercambiarlas? (S/N): ").upper()

            if confirmar == "S":
                temporal = principales[posicion]
                principales[posicion] = alternas[posicion]
                alternas[posicion] = temporal
                print("¡Preguntas intercambiadas!")
            else:
                print("No se realizaron cambios.")
        else:
            print("El nivel debe estar entre 1 y 10.")
    else:
        print("Debes escribir un número.")

    pausa()


def mostrar_pregunta(pregunta):
    print(pregunta["pregunta"])
    for opcion in pregunta["opciones"]:
        print(opcion)


def usar_comodin(nivel, pregunta):
    global saldo

    nombres = ["Cambiar pregunta", "Responder sin ganar puntos",
               "Preguntarle al público", "Pedir ayuda a un amigo",
               "Retirarse del juego"]

    while True:
        print("\n========== COMODINES ==========")
        for i in range(5):
            if comodines_usados[i]:
                print(str(i + 1) + ". " + nombres[i] + " (GASTADO)")
            else:
                print(str(i + 1) + ". " + nombres[i])
        print("0. Volver a la pregunta")

        opcion = input("Elige un comodín: ")

        if opcion == "0":
            return pregunta, False, False

        if opcion not in ["1", "2", "3", "4", "5"]:
            print("Opción no válida.")
        elif comodines_usados[int(opcion) - 1]:
            print("Ese comodín ya fue utilizado. No puedes volver a usarlo.")
        else:
            posicion = int(opcion) - 1
            comodines_usados[posicion] = True

            if opcion == "1":
                pregunta = alternas[nivel - 1]
                print("\nPregunta cambiada:")
                mostrar_pregunta(pregunta)
                return pregunta, False, False

            elif opcion == "2":
                print("Responderás esta pregunta sin ganar puntos si aciertas.")
                return pregunta, True, False

            elif opcion == "3":
                print("\nEL PUBLICO ESTA VOTANDO...")
                letras = ["A", "B", "C", "D"]
                votos = [0, 0, 0, 0]
                for i in range(100):
                    voto = random.choice(letras)
                    votos[letras.index(voto)] = votos[letras.index(voto)] + 1
                for i in range(4):
                    print(letras[i] + ":", votos[i], "%")
                print("Recuerda: el público también puede equivocarse.")
                return pregunta, False, False

            elif opcion == "4":
                recomendacion = random.choice(["A", "B", "C", "D"])
                print("Tu amigo recomienda la opción:", recomendacion)
                print("Tu amigo puede equivocarse. Decide tú.")
                return pregunta, False, False

            elif opcion == "5":
                print("Has decidido retirarte del juego.")
                print("Conservas tu saldo actual de", saldo, "puntos.")
                return pregunta, False, True


def jugar_pregunta(nivel):
    global saldo, aciertos, errores

    pregunta = principales[nivel - 1]
    sin_puntos = False

    while True:
        linea()
        print("NIVEL", nivel)
        linea()
        mostrar_pregunta(pregunta)
        print("E. Ver comodines")

        respuesta = input("Tu respuesta (A, B, C, D o E): ").upper()

        while respuesta not in ["A", "B", "C", "D", "E"]:
            print("Opción no válida.")
            respuesta = input("Escribe A, B, C, D o E: ").upper()

        if respuesta == "E":
            pregunta, comodin_sin_puntos, retirarse = usar_comodin(nivel, pregunta)
            sin_puntos = sin_puntos or comodin_sin_puntos
            if retirarse:
                return False
        else:
            break

    time.sleep(1)

    if respuesta == pregunta["respuesta"]:
        if sin_puntos:
            print("¡Correcto! Este comodín no permite ganar puntos.")
        else:
            print("¡Correcto! Ganaste 100 puntos.")
            saldo = saldo + 100
        aciertos = aciertos + 1
    else:
        print("Respuesta incorrecta. Perdiste 50 puntos.")
        print("La respuesta correcta era:", pregunta["respuesta"])
        saldo = saldo - 50
        if saldo < 0:
            saldo = 0
        errores = errores + 1

    print("Tu saldo actual es:", saldo)
    return True


def empezar():
    global partidas, comodines_usados

    partidas = partidas + 1
    saldo_inicial = saldo
    comodines_usados = [False, False, False, False, False]

    print("\n¡COMIENZA LA PARTIDA!")
    print("Son 10 niveles. Cada acierto suma 100 puntos.")
    print("Cada error resta 50 puntos.")
    print("Cada comodín se puede usar una sola vez por partida.")
    pausa()

    for nivel in range(1, 11):
        continuar = jugar_pregunta(nivel)
        if not continuar:
            break
        if nivel < 10:
            pausa()

    print("\nFIN DE LA PARTIDA")
    print("Saldo inicial:", saldo_inicial)
    print("Saldo final:", saldo)
    print("Diferencia:", saldo - saldo_inicial, "puntos")
    pausa()


def ver_estadisticas():
    linea()
    print("ESTADISTICAS")
    print("Partidas jugadas:", partidas)
    print("Respuestas correctas:", aciertos)
    print("Respuestas incorrectas:", errores)
    print("Saldo:", saldo)
    linea()
    pausa()


def menu():
    while True:
        linea()
        print("       BIENVENIDOS AL CASINO")
        print("    QUIEN QUIERE SER MILLONARIO")
        linea()
        print("A. Empezar")
        print("B. Ver saldo")
        print("C. Salir")
        print("D. Cambiar preguntas")
        print("E. Ver estadisticas")
        linea()

        opcion = input("Selecciona una opcion: ")
        opcion = opcion.upper()

        if opcion == "A":
            empezar()
        elif opcion == "B":
            ver_saldo()
        elif opcion == "C":
            print("Gracias por jugar.")
            print("Tu saldo final es:", saldo)
            break
        elif opcion == "D":
            cambiar_pregunta()
        elif opcion == "E":
            ver_estadisticas()
        else:
            print("Opcion no valida. Elige A, B, C, D o E.")


menu()
