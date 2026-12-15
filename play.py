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