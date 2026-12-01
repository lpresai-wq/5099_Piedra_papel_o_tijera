
# ============================================================
# EJERCICIO: PIEDRA, PAPEL O TIJERA
# ============================================================
#
# OBJETIVO:
# Crear un juego para dos jugadores que permita disputar
# varias rondas de piedra, papel o tijera.
#
# OPCIONES VÁLIDAS:
# - rock     -> piedra
# - paper    -> papel
# - scissors -> tijera
# - fin      -> solicitar el final del juego
#
# REGLAS:
# - Piedra gana a tijera.
# - Tijera gana a papel.
# - Papel gana a piedra.
# - Si ambos eligen lo mismo, hay empate.
#
# FINALIZACIÓN:
# El programa termina únicamente cuando los dos jugadores
# introducen "fin" en la misma ronda.
# ============================================================


# Utilizamos una tupla porque las opciones válidas
# no necesitan modificarse durante el programa.
#
# El operador "in" permitirá comprobar si una opción
# introducida pertenece a esta colección.

opciones_validas = ("rock", "paper", "scissors", "fin")


# ============================================================
# 2. FUNCIÓN PARA SOLICITAR Y VALIDAR UNA OPCIÓN
# ============================================================
#
# Esta función recibe el número del jugador (1 o 2).


def pedir_opcion(numero_jugador):

    # Este bucle se repite hasta obtener una opción válida.
    # La salida se producirá mediante return.

    while True:
        # input() devuelve una cadena de texto.
        # strip() elimina los espacios del principio
        # y del final.
        # lower() convierte el texto a minúsculas.
        # Así, " ROCK " se transforma en "rock".

        opcion = input(
            f"Jugador {numero_jugador}: "
        ).strip().lower()

        if opcion in opciones_validas:

            # La opción es correcta.
            # return devuelve su valor a quien llamó
            # a la función y termina su ejecución.

            return opcion

        # Esta instrucción solamente se ejecuta
        # cuando la opción NO es válida.

        print("Opción no válida. Inténtalo de nuevo.")


# ============================================================
# 3. INICIALIZAR LOS CONTADORES
# ============================================================
#
# Necesitamos conocer:
# - Cuántas rondas se han disputado.
# - Cuántas ha ganado el jugador 1.
# - Cuántas ha ganado el jugador 2.
# - Cuántas han terminado en empate.

rondas = 0

victorias_j1 = 0
victorias_j2 = 0

empates = 0


# ============================================================
# 4. MOSTRAR EL TÍTULO DEL JUEGO
# ============================================================

print("=== PIEDRA, PAPEL O TIJERA ===")


# ============================================================
# 5. BUCLE PRINCIPAL DEL JUEGO
# ============================================================
#
# Utilizamos while True porque no sabemos cuántas
# rondas van a jugarse.
#
# El juego continuará hasta que ambos jugadores
# introduzcan la palabra "fin".
#
# Cuando eso ocurra, utilizaremos break para salir
# del bucle.

while True:

    # Mostrar el número de la próxima ronda.

    print(f"\n--- Ronda {rondas + 1} ---")

    # ========================================================
    # 5.1. SOLICITAR LAS JUGADAS
    # ========================================================

    jugador1 = pedir_opcion(1)

    jugador2 = pedir_opcion(2)


    # ========================================================
    # 5.2. COMPROBAR SI EL JUEGO DEBE TERMINAR
    # ========================================================

    if jugador1 == "fin" and jugador2 == "fin":

        # break termina inmediatamente el while principal.
        #
        # La ejecución continuará después del bucle,
        # donde mostraremos las estadísticas finales.

        break


    # ========================================================
    # 5.3. COMPROBAR SI SOLO UNO QUIERE TERMINAR
    # ========================================================
    #
    # Si llegamos aquí, sabemos que NO han escrito
    # los dos "fin".
    #
    # Comprobamos si al menos uno lo ha introducido.
    #
    # Utilizamos or porque basta con que una de las
    # dos condiciones sea verdadera.
    #
    # En este caso la partida no debe contabilizarse.

    elif jugador1 == "fin" or jugador2 == "fin":

        print(
            "Para terminar, ambos jugadores "
            "deben introducir fin."
        )

        # continue interrumpe la iteración actual
        # y vuelve al comienzo del while.
        #
        # No se ejecutan las instrucciones siguientes.
        #
        # Por tanto:
        #
        # - No aumenta el contador de rondas.
        # - No se declara ningún ganador.
        # - No aumentan los contadores de victorias.
        #
        # Ambos jugadores deberán introducir de nuevo
        # sus opciones en la siguiente iteración.

        continue


    # ========================================================
    # 5.4. CONTABILIZAR UNA RONDA VÁLIDA
    # ========================================================
    #
    # Si llegamos a esta línea significa que:
    #
    # - Las dos opciones son válidas.
    # - Ninguno de los jugadores ha escrito "fin".

    rondas += 1


    # ========================================================
    # 5.5. COMPROBAR SI HAY EMPATE
    # ========================================================
    #
    # La primera posibilidad que comprobamos es que
    # ambos jugadores hayan elegido la misma opción.

    if jugador1 == jugador2:

        print("Empate")

        # Incrementar el contador de empates.

        empates += 1


    # ========================================================
    # 5.6. COMPROBAR SI GANA EL JUGADOR 1
    # ========================================================
    #
    # El jugador 1 gana en tres situaciones:
    #
    # 1. rock gana a scissors.
    # 2. scissors gana a paper.
    # 3. paper gana a rock.

    elif (
        (jugador1 == "rock" and jugador2 == "scissors")
        or
        (jugador1 == "scissors" and jugador2 == "paper")
        or
        (jugador1 == "paper" and jugador2 == "rock")
    ):

        print("Gana el jugador 1")

        # Incrementar las victorias del jugador 1.

        victorias_j1 += 1


    # ========================================================
    # 5.7. COMPROBAR SI GANA EL JUGADOR 2
    # ========================================================
    #
    # No es necesario escribir otras tres condiciones.
    #
    # Sabemos que:
    #
    # - Las opciones son válidas.
    # - No hay empate.
    # - No gana el jugador 1.
    #
    # Por tanto, necesariamente gana el jugador 2.

    else:

        print("Gana el jugador 2")

        # Incrementar las victorias del jugador 2.

        victorias_j2 += 1


# ============================================================
# 6. MOSTRAR EL RESUMEN FINAL
# ============================================================
#
# Estas instrucciones están FUERA del bucle while.
#
# Se ejecutarán cuando ambos jugadores introduzcan
# "fin" y el programa salga del bucle mediante break.

print("\n=== FIN DEL JUEGO ===")

print(f"Rondas jugadas: {rondas}")

print(f"Victorias jugador 1: {victorias_j1}")

print(f"Victorias jugador 2: {victorias_j2}")

print(f"Empates: {empates}")


# ============================================================
# 7. COMPROBACIÓN DE LOS CONTADORES
# ============================================================
#
# Cada ronda válida solo puede tener uno de estos resultados:
#
# - Victoria del jugador 1.
# - Victoria del jugador 2.
# - Empate.
#
# Por tanto, la suma de esos tres contadores
# debe coincidir con el número total de rondas.

assert rondas == victorias_j1 + victorias_j2 + empates

# Si la condición es verdadera, assert no muestra nada.
# Si es falsa, genera una excepción AssertionError.
#
# Esta comprobación es opcional, pero permite verificar
# durante el desarrollo que los contadores son coherentes.
