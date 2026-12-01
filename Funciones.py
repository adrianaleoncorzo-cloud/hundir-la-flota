# Funciones de Hundir la flota

import random

from variables import TAMANO_TABLERO


Instrucciones = (
    "Bienvenido al Hundir la flota. El juego consiste en lo siguiente:\n"
    "Hay 5 barcos por bando, debes hundir los barcos del enemigo antes de que "
    "hunda los tuyos.\n"
    f"El tablero consta de {TAMANO_TABLERO}x{TAMANO_TABLERO} casillas.\n"
    "Cada bando tiene 5 barcos de diferentes medidas:\n"
    "1 barco de 4 casillas, 2 de 3 casillas, 3 de 2 casillas y 4 de 1 casilla.\n"
    "En cada turno se dispara una vez. Si fallas, aparecerá AGUA y cambia el turno.\n"
    "Si aciertas, aparecerá TOCADO y seguirás disparando. Cuando hundas un barco, "
    "aparecerá HUNDIDO.\n"
    "Fácil, ¿verdad? ¡PUES A JUGAR!")

def mostrar_instrucciones():
    print(Instrucciones)

import random
from variables import TAMANO_TABLERO

# rangos de letras y numeros donde se puede jugar
letras_validas = [chr(ord("A") + indice) for indice in range(TAMANO_TABLERO)]
numeros_validos = [str(numero) for numero in range(TAMANO_TABLERO)]
                   
# Definimos pedir las coordenadas para el disparo 
def disparo():
    columna = input("Elige una columna (A-J): ").strip().upper()
    while columna not in letras_validas:
        print("Eso no vale, escribe una letra de la A a la J")
        columna = input("Elige una columna (A-J): ").strip().upper()

    fila = input("Elige una fila (1-10): ").strip()
    while fila not in numeros_validos:
        print("Eso no vale, escribe un numero del 0 al 9")
        fila = input("Elige una fila (1-10): ").strip()

    columna_numero = letras_validas.index(columna)
    fila_numero = int(fila) - 1

    return fila_numero, columna_numero

# Definimos el disparo de la maquina
def elegir_disparo_maquina(disparos_hechos):
    fila = random.randint(0, TAMANO_TABLERO - 1)
    columna = random.randint(0, TAMANO_TABLERO - 1)

    while (fila, columna) in disparos_hechos:  # comprobar disparos
        fila = random.randint(0, TAMANO_TABLERO - 1)
        columna = random.randint(0, TAMANO_TABLERO - 1)

    disparos_hechos.append((fila, columna))
    return fila, columna

