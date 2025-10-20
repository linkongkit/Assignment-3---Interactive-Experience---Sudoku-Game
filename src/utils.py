# ...existing code...
import random
import copy
from .game_logic import is_valid, board_to_string

def generate_full_board():
    board = [[0]*9 for _ in range(9)]
    def find_empty(b):
        for r in range(9):
            for c in range(9):
                if b[r][c] == 0:
                    return r, c
        return None

    def fill(b):
        pos = find_empty(b)
        if not pos:
            return True
        r, c = pos
        nums = list(range(1, 10))
        random.shuffle(nums)
        for n in nums:
            if is_valid(b, r, c, n):
                b[r][c] = n
                if fill(b):
                    return True
                b[r][c] = 0
        return False

    fill(board)
    return board

def count_solutions(board, limit=2):
    # backtracking counter with early exit
    b = copy.deepcopy(board)
    def find_empty(bd):
        for rr in range(9):
            for cc in range(9):
                if bd[rr][cc] == 0:
                    return rr, cc
        return None

    def backtrack(bd, count):
        if count >= limit:
            return count
        pos = find_empty(bd)
        if not pos:
            return count + 1
        r, c = pos
        for n in range(1, 10):
            if is_valid(bd, r, c, n):
                bd[r][c] = n
                count = backtrack(bd, count)
                bd[r][c] = 0
                if count >= limit:
                    return count
        return count

    return backtrack(b, 0)

def remove_cells_for_unique_puzzle(full_board, target_clues=30):
    # start from a solved board and remove numbers while ensuring unique solution
    board = copy.deepcopy(full_board)
    cells = [(r, c) for r in range(9) for c in range(9)]
    random.shuffle(cells)
    current_clues = 81
    for (r, c) in cells:
        if current_clues <= target_clues:
            break
        saved = board[r][c]
        board[r][c] = 0
        # check uniqueness
        sols = count_solutions(board, limit=2)
        if sols != 1:
            # putting it back if not unique
            board[r][c] = saved
        else:
            current_clues -= 1
    return board

def generate_puzzle(difficulty='medium'):
    # difficulty -> approximate clues
    if difficulty == 'easy':
        target_clues = random.randint(36, 44)
    elif difficulty == 'hard':
        target_clues = random.randint(22, 28)
    else:  # medium
        target_clues = random.randint(28, 35)

    full = generate_full_board()
    puzzle_board = remove_cells_for_unique_puzzle(full, target_clues=target_clues)
    return board_to_string(puzzle_board)

# keep a tiny examples helper
def puzzle_examples():
    return [
        "530070000600195000098000060800060003400803001700020006060000280000419005000080079",
        "100007090030020008009600500005300900010080002600004000300000010040000007007000300"
    ]

def board_from_example(index=0, randomize=False, difficulty='medium'):
    if randomize:
        return generate_puzzle(difficulty=difficulty)
    puzzles = puzzle_examples()
    return puzzles[index % len(puzzles)]