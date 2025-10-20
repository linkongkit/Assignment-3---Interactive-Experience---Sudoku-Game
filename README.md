# Sudoku — Interactive Game (Python + Pygame)
# ...existing code...

A simple interactive Sudoku implemented with Python and Pygame. Use mouse + keyboard to play, request hints, or auto-solve.

How to run (macOS)
1. Open Terminal and go to project folder:
   cd "/Users/kliflin/Desktop/Master Degree/SD5913 Creative Programming for Designers And Artists/Assignment 3/sudoku-game"

2. Create & activate virtual environment:
   python3 -m venv venv
   source venv/bin/activate

3. Install dependencies:
   pip install -r requirements.txt

4. Run the app:
   python -m src.main

Controls
- Click a cell with the mouse to select it.
- Type 1–9 to place a number.
- Backspace/Delete to clear a non-fixed cell.
- N : New puzzle (randomly generated).
- H : Hint (fills one empty cell).
- S : Solve (fills entire board).
- Conflicts are shown in red; solved message appears when complete.

Notes
- Puzzle generation creates unique puzzles; initial generation may take a few seconds.
- Adjust difficulty or add more puzzles in `src/utils.py` (function `generate_puzzle`).
- If you prefer faster generation without uniqueness checks, edit `remove_cells_for_unique_puzzle` in `src/utils.py`.

Screenshots / Demo
- (Optional) Save screenshots or GIFs in an `assets/` folder and reference them here.

License
- No license file is included in this repository. If you want to add an open license (e.g., MIT), create a `LICENSE` file in the project root.

Contributing
- Pull requests and issues are welcome. For questions or problems, open an issue in the GitHub repo.