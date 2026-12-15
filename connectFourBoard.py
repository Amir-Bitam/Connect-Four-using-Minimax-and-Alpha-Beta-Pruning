from config import ROWS, COLS, COLUMN_ORDER
import heuristics


class ConnectFourBoard:

    def __init__(self):
        # matrice 6x7, all cases a 0
        self.board = [[0] * COLS for _ in range(ROWS)]

    # fct that returns the pos of the lowest case vide in this specific col 
    def lowestEmptyRow(self, col):
        for row in range(ROWS - 1, -1, -1):  # start from bottom (5, 4, 3 ... , 0)
            if self.board[row][col] == 0: #if case empty, return its row
                return row
        return -1 # return -1 if col is full

    def getPossibleMoves(self):
        moves = []
        for col in COLUMN_ORDER:
            row = self.lowestEmptyRow(col) #recuperer la cas evide in this col
            if row != -1: # if it exists, add the move
                moves.append((row, col))
        return moves

    def makeMove(self, row, col, piece):
        self.board[row][col] = piece

    def undoMove(self, row, col):
        self.board[row][col] = 0

    #check if la ligne at the top is full 
    def isFull(self):
        return len(self.getPossibleMoves()) == 0

    # Check if il exist 4 pieces in a line
    def fourInLine(self, row, col, dRow, dCol, piece):
        endRow = row + 3 * dRow
        endCol = col + 3 * dCol
        if endRow < 0 or endRow >= ROWS or endCol < 0 or endCol >= COLS:
            return False  # we are out of the board
        for k in range(4):
            if self.board[row + k * dRow][col + k * dCol] != piece:
                return False
        return True

    #if theres 4 pieces in a row, true
    def win(self, piece):
        #  all directions : horizontal, vertical, diagonale, anti-diagonale
        directions = [(0, 1), (1, 0), (1, 1), (1, -1)]
        for row in range(ROWS):
            for col in range(COLS):
                for dRow, dCol in directions:
                    if self.fourInLine(row, col, dRow, dCol, piece):
                        return True
        return False

    #game over if one wins or a tie
    def gameOver(self):
        return self.win(1) or self.win(2) or self.isFull()

   # call fct evalutae from heuristics to evaluate a specific heuristic
    def heuristicEval(self, piece, heuristic="H2"):
      return heuristics.evaluate(self, piece, heuristic)
