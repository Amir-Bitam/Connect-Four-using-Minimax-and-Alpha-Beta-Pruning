# ----------------------------------------------------------------------
# 1) Le plateau
# ----------------------------------------------------------------------
ROWS = 6                # 6 lignes
COLS = 7                # 7 colonnes
EMPTY = 0               # case vide
PLAYER1 = 1             # rouge, joue TOUJOURS en premier
PLAYER2 = 2             # jaune
WIN_LENGTH = 4          # 4 pions alignés pour gagner

# Convention : board[row][col]
#   row = ligne   (0 en HAUT, 5 en BAS)
#   col = colonne (0 à 6, de gauche à droite)
# Un pion lâché dans une colonne tombe sur la ligne vide la PLUS BASSE
# (le plus grand row libre). Un "coup" est donc le tuple (row, col) où le pion
# va atterrir, comme dans le sujet : makeMove(row, col, piece).

# ----------------------------------------------------------------------
# 2) Les agents IA
# ----------------------------------------------------------------------
# Les heuristiques (nom -> description). Une IA = {"heuristic": "H2", "depth": 4}.
HEURISTICS = {
    "H1": "Column weights",                 # poids de chaque case (le centre vaut plus)
    "H2": "Windows of four",                # score des 69 fenêtres de 4 cases
    "H3": "Windows + threats + center",     # H2 + menaces jouables + colonne centrale
}
DEPTH_OPTIONS = [2, 4, 6]                   # profondeurs proposées dans l'interface
DEFAULT_DEPTH = 4
DEFAULT_HEURISTIC = "H3"

WIN_SCORE = 100000      # valeur d'une victoire dans le minimax
INFINITY = 10 ** 9      # valeur initiale de alpha / beta

# Ordre dans lequel on essaie les colonnes : centre d'abord. Cela améliore
# énormément l'élagage alpha-bêta (getPossibleMoves doit respecter cet ordre).
COLUMN_ORDER = [3, 2, 4, 1, 5, 0, 6]
