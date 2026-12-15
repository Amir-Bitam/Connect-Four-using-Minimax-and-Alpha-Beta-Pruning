from config import ROWS, COLS, EMPTY

# ----------------------------------------------------------------------
# MEMBRE 2
# ----------------------------------------------------------------------
# Ce fichier ne depend que de config.py : les fonctions recoivent 'board'
# (un ConnectFourBoard) et n'utilisent QUE la matrice board.board.
# Elles retournent un entier, du point de vue de 'piece' : plus grand = meilleur
# pour 'piece'. L'adversaire est (3 - piece).

# Poids de H1 : nombre de lignes de 4 qui passent par chaque case.
WEIGHTS = [
    [3, 4, 5, 7, 5, 4, 3],
    [4, 6, 8, 10, 8, 6, 4],
    [5, 8, 11, 13, 11, 8, 5],
    [5, 8, 11, 13, 11, 8, 5],
    [4, 6, 8, 10, 8, 6, 4],
    [3, 4, 5, 7, 5, 4, 3],
]


def makeWindows():
    # Retourne la liste des 69 "fenetres" : chaque fenetre = liste de 4 tuples (row, col)
    # alignes. 24 horizontales + 21 verticales + 12 diagonales + 12 anti-diagonales.
    # Pour chaque case de depart et chaque direction (0,1) (1,0) (1,1) (1,-1),
    # garder la fenetre si sa 4e case est dans le plateau.
    raise NotImplementedError


# Doit etre calculee UNE SEULE FOIS au chargement du fichier (pas a chaque
# evaluation). Une fois makeWindows ecrite, remplacer la ligne ci-dessous par :
#     WINDOWS = makeWindows()
# (en attendant, le fichier peut etre importe par les autres membres)
WINDOWS = []


def h1(board, piece):
    # H1 : poids des cases.
    # score = somme des WEIGHTS de mes pions - somme des WEIGHTS des pions adverses.
    raise NotImplementedError


def h2(board, piece):
    # H2 : fenetres de 4 cases. Pour chacune des 69 fenetres, compter mes pions
    # (own), les pions adverses (opp) et les cases vides (emp) :
    #     own == 4                 : +100
    #     own == 3 et emp == 1     : +5
    #     own == 2 et emp == 2     : +2
    #     opp == 3 et emp == 1     : -4
    # (une fenetre qui contient des pions des deux joueurs ne rapporte rien)
    raise NotImplementedError


def h3(board, piece):
    # H3 : comme H2, mais attentive aux menaces JOUABLES + colonne centrale.
    # Une case vide est "jouable" si elle est sur la ligne du bas (row == ROWS - 1)
    # ou si la case juste en dessous (row + 1) est deja occupee.
    #     own == 4                 : +100
    #     own == 3 et emp == 1     : +10 si la case vide est jouable, sinon +5
    #     own == 2 et emp == 2     : +2
    #     opp == 3 et emp == 1     : -9 si la case vide est jouable, sinon -4
    # Bonus colonne centrale (col 3) : +3 par pion à moi, -3 par pion adverse.
    raise NotImplementedError


def evaluate(board, piece, name):
    # Aiguillage utilise par ConnectFourBoard.heuristicEval :
    # "H1" -> h1, "H2" -> h2, "H3" -> h3 (sinon, h2 par defaut).
    raise NotImplementedError
