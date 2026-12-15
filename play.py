import time

from config import PLAYER1, PLAYER2, WIN_SCORE, INFINITY
from connectFourBoard import ConnectFourBoard


class Play:

    # ------------------------------------------------------------------
    # MEMBRE 1
    # ------------------------------------------------------------------
    def __init__(self, agent1=None, agent2=None):
        # agent = None si c'est un HUMAIN, sinon un dictionnaire d'IA :
        #     {"heuristic": "H3", "depth": 4}
        # Human vs AI : (None, {...}) l'humain commence, ou ({...}, None) l'IA commence.
        # AI vs AI    : ({...}, {...}).
        # Le joueur 1 (rouge) joue TOUJOURS en premier.
        #
        # Attributs (CONTRAT avec gui.py) :
        #     self.board    = ConnectFourBoard()
        #     self.agents   = {PLAYER1: agent1, PLAYER2: agent2}
        #     self.current  = PLAYER1      (le joueur dont c'est le tour)
        #     self.over     = False        (True quand la partie est finie)
        #     self.winner   = 0            (1 ou 2 si victoire ; 0 = pas fini OU match nul)
        #     self.moves    = []           (liste de tuples (piece, row, col))
        #     self.nodes    = {PLAYER1: 0, PLAYER2: 0}     (noeuds explores par chaque IA, total)
        #     self.time     = {PLAYER1: 0.0, PLAYER2: 0.0} (secondes de reflexion de chaque IA, total)
        #     self.searchNodes = 0         (compteur du minimax en cours, remis a 0 a chaque coup)
        raise NotImplementedError

    def isHumanTurn(self):
        # True si le joueur courant est un humain (self.agents[self.current] is None).
        raise NotImplementedError

    def playMove(self, row, col):
        # Joue le coup (row, col) pour le joueur courant (utilise par humanTurn
        # ET computerTurn) :
        #     1. self.board.makeMove(row, col, self.current)
        #     2. ajouter (self.current, row, col) a self.moves
        #     3. si self.board.win(self.current) : self.over = True ; self.winner = self.current
        #        sinon si self.board.isFull()    : self.over = True (nul, winner reste 0)
        #        sinon                           : passer la main (1 -> 2, 2 -> 1)
        raise NotImplementedError

    def humanTurn(self, col):
        # Tour de l'humain : col = colonne cliquee dans l'interface.
        # Retourne le coup joue (row, col), ou None si le coup est refuse
        # (partie finie, pas le tour d'un humain, colonne pleine).
        # Chercher dans self.board.getPossibleMoves() le coup dont la colonne
        # vaut col, puis self.playMove(row, col).
        raise NotImplementedError

    # ------------------------------------------------------------------
    # MEMBRE 2
    # ------------------------------------------------------------------
    def computerTurn(self):
        # Tour de l'IA du joueur courant. Retourne le coup joue (row, col),
        # ou None si c'est le tour d'un humain ou si la partie est finie.
        #     piece = self.current ; agent = self.agents[piece]
        #     self.searchNodes = 0 ; debut = time.perf_counter()
        #     score, move = self.MinimaxAlphaBetaPruning(self.board, agent["depth"],
        #                       -INFINITY, INFINITY, True, piece, agent["heuristic"])
        #     self.nodes[piece] += self.searchNodes
        #     self.time[piece] += time.perf_counter() - debut
        #     self.playMove(move[0], move[1])
        #     return move
        raise NotImplementedError

    def MinimaxAlphaBetaPruning(self, board, depth, alpha, beta, maximizing, piece, heuristic):
        # Retourne (score, move) : move = (row, col), ou None sur une feuille.
        # 'piece' = le pion de l'IA qui cherche (TOUJOURS le meme dans tout
        # l'arbre : le score est toujours du point de vue de cette IA).
        # maximizing = True quand c'est a l'IA de jouer a ce noeud, False pour l'adversaire.
        # Adversaire = PLAYER1 + PLAYER2 - piece.
        #
        # ORDRE EXACT (les valeurs de controle du README en dependent) :
        #     1. self.searchNodes += 1
        #     2. si board.win(piece)    : return WIN_SCORE + depth, None
        #        si board.win(adversaire): return -WIN_SCORE - depth, None
        #        (le "+ depth" prefere une victoire rapide / une defaite tardive)
        #     3. moves = board.getPossibleMoves() ; si vide (nul) : return 0, None
        #     4. si depth == 0 : return board.heuristicEval(piece, heuristic), None
        #     5. maximizing : best = -INFINITY ; best_move = moves[0]
        #           pour chaque (row, col) de moves :
        #               board.makeMove(row, col, piece)
        #               score = appel recursif (depth - 1, alpha, beta, False, ...)[0]
        #               board.undoMove(row, col)
        #               si score > best (STRICT) : best = score ; best_move = (row, col)
        #               alpha = max(alpha, best)
        #               si alpha >= beta : break      (coupure)
        #           return best, best_move
        #        minimizing : symetrique avec l'adversaire, best = INFINITY, score < best,
        #           beta = min(beta, best), meme coupure.
        raise NotImplementedError
