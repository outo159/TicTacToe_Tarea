"""
Tic Tac Toe Player
"""

import math
import copy

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """
    conteo_x = sum(fila.count(X) for fila in board)
    conteo_o = sum(fila.count(O) for fila in board)
    
    if conteo_x <= conteo_o:
        return X
    else:
        return O


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    acciones_posibles = set()

    for fila in range(3):
        for columna in range(3):
            if board[fila][columna] == EMPTY:
                acciones_posibles.add((fila, columna))

    return acciones_posibles


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    if action not in actions(board):
        raise Exception("Invalid action")

    nuevo_tablero = copy.deepcopy(board)
    fila, columna = action
    nuevo_tablero[fila][columna] = player(board)

    return nuevo_tablero


def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    lineas = []

    lineas.extend(board)
    lineas.extend([[board[0][columna], board[1][columna], board[2][columna]] for columna in range(3)])
    lineas.append([board[0][0], board[1][1], board[2][2]])
    lineas.append([board[0][2], board[1][1], board[2][0]])

    for linea in lineas:
        if linea[0] is not EMPTY and linea[0] == linea[1] == linea[2]:
            return linea[0]

    return None


def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    return winner(board) is not None or len(actions(board)) == 0


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    ganador_tablero = winner(board)

    if ganador_tablero == X:
        return 1
    if ganador_tablero == O:
        return -1
    return 0


def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    if terminal(board):
        return None

    jugador_actual = player(board)

    if jugador_actual == X:
        mejor_puntaje = -math.inf
        mejor_accion = None

        for accion in actions(board):
            puntaje = min_value(result(board, accion))
            if puntaje > mejor_puntaje:
                mejor_puntaje = puntaje
                mejor_accion = accion

        return mejor_accion

    mejor_puntaje = math.inf
    mejor_accion = None

    for accion in actions(board):
        puntaje = max_value(result(board, accion))
        if puntaje < mejor_puntaje:
            mejor_puntaje = puntaje
            mejor_accion = accion

    return mejor_accion


def max_value(board):
    """
    Returns the highest utility X can force from the board.
    """
    if terminal(board):
        return utility(board)

    valor = -math.inf
    for accion in actions(board):
        valor = max(valor, min_value(result(board, accion)))

    return valor


def min_value(board):
    """
    Returns the lowest utility O can force from the board.
    """
    if terminal(board):
        return utility(board)

    valor = math.inf
    for accion in actions(board):
        valor = min(valor, max_value(result(board, accion)))

    return valor
