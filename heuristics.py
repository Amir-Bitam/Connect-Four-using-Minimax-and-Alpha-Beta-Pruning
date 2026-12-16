from config import ROWS, COLS, EMPTY

WEIGHTS = [
    [3, 4, 5, 7, 5, 4, 3],
    [4, 6, 8, 10, 8, 6, 4],
    [5, 8, 11, 13, 11, 8, 5],
    [5, 8, 11, 13, 11, 8, 5],
    [4, 6, 8, 10, 8, 6, 4],
    [3, 4, 5, 7, 5, 4, 3],
]


def makeWindows():
    windows = []
    for row in range(ROWS):
        for col in range(COLS - 3):
            window = [
                (row, col),
                (row, col + 1),
                (row, col + 2),
                (row, col + 3)
            ]
            windows.append(window) #les wesmou horizontale

    for row in range(ROWS - 3):
        for col in range(COLS):
            window = [
                (row, col),
                (row + 1, col),
                (row + 2, col),
                (row + 3, col)
            ]
            windows.append(window) #les wesmou verticale 

    for row in range(ROWS - 3):
        for col in range(COLS - 3):
            window = [
                (row, col),
                (row + 1, col + 1),
                (row + 2, col + 2),
                (row + 3, col + 3)
            ]
            windows.append(window) # les wesmou descendante

    for row in range(ROWS - 3):
        for col in range(3, COLS):
            window = [
                (row, col),
                (row + 1, col - 1),
                (row + 2, col - 2),
                (row + 3, col - 3)
            ]
            windows.append(window) # les wesmou ascendante ( fly high ( i have a fever ))

    return windows

WINDOWS = makeWindows()



def h1(board, piece):
    score = 0
    for row in range(ROWS):
        for col in range(COLS):
            cell = board.board[row][col]
            if cell == piece:
                score += WEIGHTS[row][col]

            elif cell == 3 - piece:
                score -= WEIGHTS[row][col]

    return score
    

def h2(board, piece):
    score = 0

    for window in WINDOWS:
        own = 0
        opp = 0
        emp = 0

        for row, col in window:
            cell = board.board[row][col]

            if cell == piece:
                own += 1
            elif cell == 3 - piece:
                opp += 1
            else:
                emp += 1

        
        if own == 4:
            score += 100
        elif own == 3 and emp == 1:
            score += 5
        elif own == 2 and emp == 2:
            score += 2
        elif opp == 3 and emp == 1:
            score -= 4

    return score



def h3(board, piece):
    score = 0
    for window in WINDOWS:
        own = 0
        opp = 0
        emp = 0
        playable = False

        for row, col in window:
            cell = board.board[row][col]  #am sorry i if i struggle to explain this i did not sleep T_T

            if cell == piece:
                own += 1
            elif cell == 3 - piece:
                opp += 1
            else:
                emp += 1

                if row == ROWS - 1 or board.board[row + 1][col] != EMPTY:
                    playable = True

        if own == 4:
            score += 100

        elif own == 3 and emp == 1:
            if playable:
                score += 10
            else:
                score += 5

        elif own == 2 and emp == 2:
                score += 2

        elif opp == 3 and emp == 1:
            if playable:
                score -= 9
            else:
                score -= 4

    for row in range(ROWS):
        if board.board[row][3] == piece:
            score += 3
        elif board.board[row][3] == 3 - piece:
            score -= 3

    return score


def evaluate(board, piece, name):
    if name == "H1":
        return h1(board, piece)
    elif name == "H2":
        return h2(board, piece)
    elif name == "H3":
        return h3(board, piece)
    else:
        return h2(board, piece)

