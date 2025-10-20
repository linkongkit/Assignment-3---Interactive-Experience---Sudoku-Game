# ...existing code...
import copy

def parse_puzzle(puzzle_str):
    """Parse 81-char puzzle string (0 or . for empties) into 9x9 list."""
    board = []
    clean = puzzle_str.replace(".", "0")
    for i in range(9):
        row = [int(ch) for ch in clean[i*9:(i+1)*9]]
        board.append(row)
    return board

def board_to_string(board):
    return "".join(str(cell) for row in board for cell in row)

def find_empty(board):
    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                return r, c
    return None

def is_valid(board, row, col, num):
    # Check row
    for c in range(9):
        if c != col and board[row][c] == num:
            return False
    # Check column
    for r in range(9):
        if r != row and board[r][col] == num:
            return False
    # Check box
    br, bc = 3 * (row // 3), 3 * (col // 3)
    for r in range(br, br+3):
        for c in range(bc, bc+3):
            if (r, c) != (row, col) and board[r][c] == num:
                return False
    return True

def solve(board):
    empty = find_empty(board)
    if not empty:
        return True
    r, c = empty
    for n in range(1, 10):
        if is_valid(board, r, c, n):
            board[r][c] = n
            if solve(board):
                return True
            board[r][c] = 0
    return False

def solved(board):
    for r in range(9):
        for c in range(9):
            if board[r][c] == 0 or not is_valid(board, r, c, board[r][c]):
                return False
    return True

def get_hint(board):
    bcopy = copy.deepcopy(board)
    if solve(bcopy):
        for r in range(9):
            for c in range(9):
                if board[r][c] == 0:
                    return r, c, bcopy[r][c]
    return None