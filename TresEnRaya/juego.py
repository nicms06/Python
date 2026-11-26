TAMANO = 3
VACIO = "."

def crear_tablero():
    return [[VACIO for _ in range(TAMANO)] for _ in range(TAMANO)]


def mostrar_tablero(tablero):
    print("    1 2 3")
    for numero, fila in enumerate(tablero, start=1):
        print(f"{numero}   " + " ".join(fila))


def jugada_valida(tablero, fila, columna):
    if not (1 <= fila <= TAMANO and 1 <= columna <= TAMANO):
        return False
    return tablero[fila - 1][columna - 1] == VACIO


def colocar_ficha(tablero, fila, columna, simbolo):
    if not jugada_valida(tablero, fila, columna):
        raise ValueError("Jugada no válida o casilla ocupada")
    tablero[fila - 1][columna - 1] = simbolo


def comprobar_ganador(tablero):
    for i in range(TAMANO):
        if tablero[i][0] != VACIO and tablero[i][0] == tablero[i][1] == tablero[i][2]:
            return tablero[i][0]
        if tablero[0][i] != VACIO and tablero[0][i] == tablero[1][i] == tablero[2][i]:
            return tablero[0][i]

    if tablero[0][0] != VACIO and tablero[0][0] == tablero[1][1] == tablero[2][2]:
        return tablero[0][0]
    if tablero[0][2] != VACIO and tablero[0][2] == tablero[1][1] == tablero[2][0]:
        return tablero[0][2]

    return None


def tablero_lleno(tablero):
    for fila in tablero:
        for casilla in fila:
            if casilla == VACIO:
                return False
    return True


def pedir_jugada(tablero):
    while True:
        entrada = input("Introduce fila y columna (ej. 1 2 o 1,2): ").strip()
        entrada = entrada.replace(",", " ")
        partes = entrada.split()

        if len(partes) != 2 or not (partes[0].isdigit() and partes[1].isdigit()):
            print("Formato no válido. Escribe dos números entre 1 y 3 (ej. 2 2).")
            continue

        fila = int(partes[0])
        columna = int(partes[1])

        if not (1 <= fila <= TAMANO and 1 <= columna <= TAMANO):
            print("Posición fuera de rango. Las filas y columnas van del 1 al 3.")
        elif not jugada_valida(tablero, fila, columna):
            print("Esa casilla ya está ocupada. Elige otra.")
        else:
            return fila, columna


def enviar_mensaje(conexion, mensaje):
    datos = (mensaje + "\n").encode("utf-8")
    conexion.sendall(datos)


def recibir_mensaje(conexion):
    datos = bytearray()
    terminado = False

    while not terminado:
        fragmento = conexion.recv(1)
        if not fragmento:
            raise ConnectionError("El otro jugador se ha desconectado")
        if fragmento == b"\n":
            terminado = True
        else:
            datos.extend(fragmento)
            if len(datos) > 64:
                raise ValueError("Mensaje demasiado largo")

    return datos.decode("utf-8")


def jugar(conexion, empieza):
    tablero = crear_tablero()
    mi_ficha = "X" if empieza else "O"
    ficha_rival = "O" if empieza else "X"
    mi_turno = empieza
    partida_terminada = False

    print("\n¡Partida de Tres en Raya iniciada!")
    print(f"Juegas con '{mi_ficha}'. Casillas libres marcadas con '{VACIO}'.")

    while not partida_terminada:
        print("\nTablero actual:")
        mostrar_tablero(tablero)

        if mi_turno:
            print(f"\n--- TU TURNO ({mi_ficha}) ---")
            fila, columna = pedir_jugada(tablero)
            colocar_ficha(tablero, fila, columna, mi_ficha)
            enviar_mensaje(conexion, f"JUGADA|{fila}|{columna}")
        else:
            print(f"\n--- TURNO DEL RIVAL ({ficha_rival}) ---")
            print("Esperando jugada...")
            mensaje = recibir_mensaje(conexion)
            partes = mensaje.split("|")

            if (len(partes) != 3 or partes[0] != "JUGADA"
                    or not (partes[1].isdigit() and partes[2].isdigit())):
                raise ValueError("Mensaje inesperado: " + mensaje)

            fila = int(partes[1])
            columna = int(partes[2])
            colocar_ficha(tablero, fila, columna, ficha_rival)
            print(f"El rival ha colocado '{ficha_rival}' en ({fila}, {columna}).")

        ganador = comprobar_ganador(tablero)
        if ganador is not None:
            print("\nTablero final:")
            mostrar_tablero(tablero)
            if ganador == mi_ficha:
                print("\n¡HAS GANADO! Has conseguido tres en raya.")
            else:
                print("\nHAS PERDIDO. El rival ha conseguido tres en raya.")
            partida_terminada = True
        elif tablero_lleno(tablero):
            print("\nTablero final:")
            mostrar_tablero(tablero)
            print("\n¡EMPATE! El tablero está completo y no hay ganador.")
            partida_terminada = True
        else:
            mi_turno = not mi_turno