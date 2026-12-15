import time

from config import PLAYER1, PLAYER2, WIN_SCORE, INFINITY
from connectFourBoard import ConnectFourBoard


class Play:

    def __init__(self, agent1=None, agent2=None):
        self.board = ConnectFourBoard()
        self.agents = {PLAYER1: agent1, PLAYER2: agent2}
        self.current = PLAYER1 #always start with player 1
        self.over = False
        self.winner = 0
        self.moves = [] #history of moves 

        self.nodes = {PLAYER1: 0, PLAYER2: 0} # noeuds explored by each player (pour statistiques)
        self.time = {PLAYER1: 0.0, PLAYER2: 0.0}
        self.searchNodes = 0 # cpteur for minmax

    #check if the courant joueur is none or not (if its none = human player)
    def isHumanTurn(self):
        return self.agents[self.current] is None

    def playMove(self, row, col):
        # make the move
        self.board.makeMove(row, col, self.current)

        # add to historique
        self.moves.append((self.current, row, col))

        # check if the current wins
        if self.board.win(self.current):
            self.over = True
            self.winner = self.current

        # if its not a win, we check if the board is full
        elif self.board.isFull():
            self.over = True

        # else, its the othe player's turn
        elif self.current == PLAYER1:
            self.current = PLAYER2
        else:
            self.current = PLAYER1

    def humanTurn(self, col):
        # skip it if the match is over or its not the human turn
        if self.over or not self.isHumanTurn():
            return None

        #find the row possible in la colonne that the player clicked
        for row, c in self.board.getPossibleMoves():
            if c == col:
                self.playMove(row, c)
                return (row, c)
        return None #if the colonne is full


    def computerTurn(self):
        # skip it if the match is over or its not the computer turn
        if self.over or self.isHumanTurn():
            return None

        piece = self.current
        agent = self.agents[piece] #config of this agent (heuristics etc)

        self.searchNodes = 0 #reinitialiser search nodes
        debut = time.perf_counter() #start timer

        #call minmaxaplhabetapruning to find the best move to do
        score, move = self.MinimaxAlphaBetaPruning( 
            self.board, agent["depth"], -INFINITY, INFINITY, True,
            piece, agent["heuristic"])

        #update stats
        self.nodes[piece] += self.searchNodes
        self.time[piece] += time.perf_counter() - debut

        #play the best move that we founds
        self.playMove(move[0], move[1])
        return move

    def MinimaxAlphaBetaPruning(self, board, depth, alpha, beta, maximizing, piece, heuristic):
        adversaire = PLAYER1 + PLAYER2 - piece #find piece of enemy

        # we count ce noeud
        self.searchNodes += 1

        # check if its a win for either party
        if board.win(piece):
            return WIN_SCORE + depth, None
        if board.win(adversaire):
            return -WIN_SCORE - depth, None

        # if no moves left, return none
        moves = board.getPossibleMoves()
        if len(moves) == 0:
            return 0, None

        # if we got to bottom, we call eval
        if depth == 0:
            return board.heuristicEval(piece, heuristic), None

        #if we're max
        if maximizing:
            best = -INFINITY #initialize
            bestMove = moves[0]
            for row, col in moves:
                board.makeMove(row, col, piece) #i call appel recursive for chaque move
                score = self.MinimaxAlphaBetaPruning(
                    board, depth - 1, alpha, beta, False, piece, heuristic)[0]
                board.undoMove(row, col)
                if score > best:            # see if this branch give me higher score
                    best = score
                    bestMove = (row, col)
                alpha = max(alpha, best)
                if alpha >= beta: #if this branch is worse than what i already have, elagage
                    break
            return best, bestMove

        # si c le min
        best = INFINITY
        bestMove = moves[0]
        for row, col in moves:
            board.makeMove(row, col, adversaire)
            score = self.MinimaxAlphaBetaPruning(
                board, depth - 1, alpha, beta, True, piece, heuristic)[0]
            board.undoMove(row, col)
            if score < best:                #see if this branch give me lower score
                best = score
                bestMove = (row, col)
            beta = min(beta, best)
            if alpha >= beta:               # coupure
                break
        return best, bestMove