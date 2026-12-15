from config import ROWS, COLS, EMPTY, WIN_LENGTH, COLUMN_ORDER
import heuristics


class ConnectFourBoard:

    # ------------------------------------------------------------------
    # MEMBRE 1
    # ------------------------------------------------------------------
    def __init__(self):
        # self.board : matrice ROWS x COLS remplie de EMPTY (0).
        # Construire avec deux boucles for + append (pas [[0] * COLS] * ROWS :
        # toutes les lignes seraient la meme liste en memoire).
        raise NotImplementedError

    def getPossibleMoves(self):
        # Retourne la liste des coups possibles : un tuple (row, col) par colonne
        # NON pleine = (ligne vide la plus basse de la colonne, colonne).
        # Parcourir les colonnes dans l'ordre de COLUMN_ORDER (centre d'abord) !
        # Colonne pleine <=> board[0][col] != EMPTY.
        # Plateau vide -> [(5, 3), (5, 2), (5, 4), (5, 1), (5, 5), (5, 0), (5, 6)]
        raise NotImplementedError

    def makeMove(self, row, col, piece):
        # Pose le pion 'piece' (1 ou 2) en (row, col). Pas de verification :
        # l'appelant utilise un coup de getPossibleMoves().
        raise NotImplementedError

    def undoMove(self, row, col):
        # Annule makeMove : remet la case (row, col) a EMPTY.
        # (Methode en plus du sujet : le minimax joue un coup, explore, puis
        # l'annule. Beaucoup plus rapide que de copier tout le plateau.)
        raise NotImplementedError

    def win(self, piece):
        # True si 'piece' a 4 pions alignes : horizontal, vertical, diagonale
        # ou anti-diagonale. Pour chaque case de depart (row, col) et chaque
        # direction (0,1) (1,0) (1,1) (1,-1), tester si les 4 cases
        # (row + k*dr, col + k*dc), k = 0..3, sont dans le plateau ET valent piece.
        raise NotImplementedError

    def isFull(self):
        # True si plus aucune colonne n'est jouable (ligne du haut pleine).
        raise NotImplementedError

    def gameOver(self):
        # True si le joueur 1 a gagne, ou le joueur 2 a gagne, ou le plateau est plein (nul).
        raise NotImplementedError

    def heuristicEval(self, piece, heuristic="H2"):
        # Evalue la position du point de vue de 'piece' (plus grand = meilleur
        # pour piece) avec l'heuristique "H1", "H2" ou "H3" (code du membre 2) :
        #     return heuristics.evaluate(self, piece, heuristic)
        raise NotImplementedError
