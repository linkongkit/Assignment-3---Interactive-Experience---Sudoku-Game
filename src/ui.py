# ...existing code...
import pygame
import copy
from .game_logic import parse_puzzle, is_valid, solve, get_hint, solved

WIDTH = 540
HEIGHT = 600
CELL = WIDTH // 9

COL_BG = (245, 245, 245)
COL_GRID = (50, 50, 50)
COL_FIXED = (30, 30, 30)
COL_USER = (0, 70, 200)
COL_CONFLICT = (200, 30, 30)
COL_HIGHLIGHT = (173, 216, 230)

pygame.init()
pygame.font.init()
FONT = pygame.font.SysFont("Arial", 28)

def draw_board(surface, board, fixed, selected, conflicts):
    surface.fill(COL_BG)
    # highlight selected cell
    if selected:
        sr, sc = selected
        pygame.draw.rect(surface, COL_HIGHLIGHT, (sc*CELL, sr*CELL, CELL, CELL))
    # draw numbers
    for r in range(9):
        for c in range(9):
            val = board[r][c]
            if val != 0:
                color = COL_FIXED if fixed[r][c] else COL_USER
                if (r, c) in conflicts:
                    color = COL_CONFLICT
                text = FONT.render(str(val), True, color)
                rect = text.get_rect(center=(c*CELL + CELL//2, r*CELL + CELL//2))
                surface.blit(text, rect)
    # grid lines
    for i in range(10):
        w = 3 if i % 3 == 0 else 1
        pygame.draw.line(surface, COL_GRID, (i*CELL, 0), (i*CELL, WIDTH), w)
        pygame.draw.line(surface, COL_GRID, (0, i*CELL), (WIDTH, i*CELL), w)
    # status text
    status_font = pygame.font.SysFont("Arial", 18)
    status = status_font.render("Click cell, type 1-9. Backspace to clear. N new, H hint, S solve.", True, (20,20,20))
    surface.blit(status, (10, WIDTH + 10))

def find_conflicts(board):
    conflicts = set()
    for r in range(9):
        for c in range(9):
            v = board[r][c]
            if v == 0:
                continue
            if not is_valid(board, r, c, v):
                conflicts.add((r, c))
    return conflicts

def run(puzzle_str):
    board = parse_puzzle(puzzle_str)
    fixed = [[board[r][c] != 0 for c in range(9)] for r in range(9)]
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Sudoku")
    clock = pygame.time.Clock()
    selected = None
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                x, y = event.pos
                if x < WIDTH and y < WIDTH:
                    col = x // CELL
                    row = y // CELL
                    selected = (row, col)
            elif event.type == pygame.KEYDOWN:
                # new puzzle
                if event.key == pygame.K_n:
                    return "new"
                # solve puzzle (fill all)
                if event.key == pygame.K_s:
                    bcopy = copy.deepcopy(board)
                    if solve(bcopy):
                        board = bcopy
                    continue
                # hint (fill one empty cell)
                if event.key == pygame.K_h:
                    h = get_hint(board)
                    if h:
                        r, c, val = h
                        # don't overwrite fixed (shouldn't happen)
                        if not fixed[r][c]:
                            board[r][c] = val
                    continue
                # cell editing (only if a non-fixed cell selected)
                if selected and not fixed[selected[0]][selected[1]]:
                    # clear
                    if event.key in (pygame.K_BACKSPACE, pygame.K_DELETE):
                        board[selected[0]][selected[1]] = 0
                    else:
                        # numeric keys (both main keys and keypad)
                        ch = event.unicode
                        if ch and ch.isdigit():
                            n = int(ch)
                            if 1 <= n <= 9:
                                board[selected[0]][selected[1]] = n
        conflicts = find_conflicts(board)
        draw_board(screen, board, fixed, selected, conflicts)
        if solved(board):
            small = pygame.font.SysFont("Arial", 36)
            txt = small.render("Solved! Press N for new puzzle.", True, (0,150,0))
            screen.blit(txt, (10, WIDTH - 40))
        pygame.display.flip()
        clock.tick(30)
    pygame.quit()
# ...existing code...