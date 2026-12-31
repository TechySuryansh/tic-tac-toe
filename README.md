# Tic Tac Toe with NumPy

Two players take turns in the same browser tab. X goes first. Click an open square to play. Three matching marks in a row, column, or diagonal win. A full board with no winner is a draw. Click **New game** to clear the board.

## Run the game

```sh
python3.14 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open `http://localhost:8501` if the browser doesn't open automatically. In this workspace, `/usr/local/bin/python3 -m streamlit run app.py` also works with the installed dependencies.

To play in the terminal, run `python hello.py` and enter the number of an open square.

## How it works

Streamlit keeps the game in session state between clicks. The board is a 3×3 NumPy array. Empty squares contain `0`, X uses `1`, and O uses `2`. To check for a win, the game compares the board with the current player's number and uses NumPy's `all()` to check the rows, columns, and both diagonals.
