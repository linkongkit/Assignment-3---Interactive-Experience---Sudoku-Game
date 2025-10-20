# ...existing code...
from .utils import board_from_example, generate_puzzle
from .ui import run

def main():
    # start with one generated puzzle
    puzzle = generate_puzzle()
    while True:
        action = run(puzzle)
        if action == "new":
            puzzle = generate_puzzle()
            continue
        else:
            break

if __name__ == "__main__":
    main()