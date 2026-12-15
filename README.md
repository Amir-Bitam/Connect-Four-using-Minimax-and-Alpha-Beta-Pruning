# Connect Four

This project models the Connect Four game and plays it with a minimax search
with alpha-beta pruning. The board has 7 columns and 6 rows. Two players drop
pieces in turn; a piece falls to the lowest empty cell of its column. The first
player to align four pieces (horizontally, vertically, diagonally or
anti-diagonally) wins. If the board is full with no alignment, the game is a
draw.

> **Project status:** the Connect Four interface is implemented.

## Problem formulation

- **State:** a 6 × 7 matrix `board[row][col]` (`row` 0 is the top). `0` is an
  empty cell, `1` is player 1 (red, always plays first) and `2` is player 2
  (yellow).
- **Moves:** one per non-full column, written `(row, col)` where the piece lands.
- **Goal test:** four aligned pieces of the same player, or a full board (draw).
- **Evaluation:** a heuristic gives a score to a non-final state, from the point
  of view of one player.

## AI agents

The computer chooses its move with `MinimaxAlphaBetaPruning`, up to a chosen
depth, with one of three heuristics configured in [`config.py`](config.py):

| Heuristic | Idea |
|---|---|
| H1 Column weights | Each cell has a weight (number of lines of four through it); score = my weights − opponent weights. |
| H2 Windows of four | Score each of the 69 windows of four cells by how many pieces each player has in it. |
| H3 Windows + threats + center | H2, with a bigger score for threats that can be played immediately, plus a bonus for the center column. |

Two settings are available in the interface: **Human vs AI** and
**AI vs AI** (each agent has its own heuristic and depth). The interface keeps
a table of the games played during the session.

## Interface

Choose the game mode, heuristic and search depth from the menu. AI vs AI also
offers Fast, Normal and Slow move speeds. The session table compares completed
games, and the game-over screen provides Rematch, New game and Clear table
options.

## Requirements

- Python 3
- `pygame-ce` for the graphical interface

```bash
python -m pip install -r requirements.txt
```

## Launch the interface

```bash
python main.py
```

## Project structure

| File | Purpose |
|---|---|
| [`main.py`](main.py) | Entry point for the graphical application. |
| [`config.py`](config.py) | Board settings, piece values, heuristics, depths and search constants. |
| [`connectFourBoard.py`](connectFourBoard.py) | `ConnectFourBoard`: the state, possible moves, win test and evaluation. |
| [`heuristics.py`](heuristics.py) | The three evaluation functions H1, H2 and H3. |
| [`play.py`](play.py) | `Play`: game flow, human turn, computer turn and `MinimaxAlphaBetaPruning`. |
| [`gui.py`](gui.py) | Pygame menu, game screen and session results table. |

---

## Team split and checks (remove this section before submitting)

| Member | Work |
|---|---|
| 1 | `connectFourBoard.py` (push it first: everyone depends on it) and the first half of `play.py` (`__init__`, `isHumanTurn`, `playMove`, `humanTurn`). |
| 2 | `heuristics.py` and the second half of `play.py` (`computerTurn`, `MinimaxAlphaBetaPruning`). |
| 3 | `gui.py` and `main.py`, then the final README. |

Shared contract: the attributes and method names written in the comments of
`play.py` and `connectFourBoard.py`. `heuristics.py` only reads `board.board`,
so member 2 can test it on hand-made matrices without waiting for member 1.

**Checks to run by hand** (no test files; use a Python shell):

- There are 69 windows of four cells (24 + 21 + 12 + 12).
- Empty board, `getPossibleMoves()` returns `[(5, 3), (5, 2), (5, 4), (5, 1), (5, 5), (5, 0), (5, 6)]`.
- Empty board: H1, H2 and H3 all give `0`. With one red piece at `(5, 3)`:
  red gets H1 = 7, H2 = 0, H3 = 3, and yellow gets H1 = -7, H2 = 0, H3 = -3.
- Search from the empty board for player 1 with H2 (`Play(None, None)` then
  `p.MinimaxAlphaBetaPruning(p.board, depth, -10**9, 10**9, True, 1, "H2")`, nodes in `p.searchNodes`).
  Same result with and without cuts; only the node count changes (remove the `break` to get the pure minimax):

  | Depth | Result | Pure minimax | Alpha-beta |
  |---|---|---|---|
  | 3 | `(2, (5, 3))` | 400 nodes | 82 nodes |
  | 4 | `(0, (5, 3))` | 2801 nodes | 304 nodes |
  | 5 | `(6, (5, 3))` | 19608 nodes | 947 nodes |

- Block: red at `(5,0)`, `(4,0)`, `(3,0)` and yellow at `(5,6)`, `(5,5)`; yellow to move, depth 3,
  any heuristic: the move is `(2, 0)`.
- Win: red at `(5,0)`, `(5,1)`, `(5,2)` and yellow at `(4,0)`, `(4,1)`, `(4,2)`; red to move, depth 2:
  the move is `(5, 3)` with score `100001` (`WIN_SCORE` + remaining depth).
- A deeper agent must beat a shallower one with the same heuristic, whatever the color
  (for example H2 depth 6 against H2 depth 2).
- Speed (Python 3.12): depth 7 from the empty board takes about 0.2 s, and a full game H3 against H2
  at depth 7 takes about 3 s in total. If yours is much slower, check that you use `undoMove` instead of
  copying the board and that `getPossibleMoves` is ordered from the center.
