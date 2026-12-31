"""Two-player Tic Tac Toe with a NumPy board."""

import numpy as np


SYMBOLS = (" ", "X", "O")


def display_board(board):
    """Show player symbols and label empty squares with their move numbers."""
    print()
    for row_index, row in enumerate(board):
        if row_index:
            print("---+---+---")
        cells = [
            SYMBOLS[value] if value else str(row_index * 3 + column_index + 1)
            for column_index, value in enumerate(row)
        ]
        print(" " + " | ".join(cells) + " ")
    print()


def has_won(board, player):
    """Check whether the player fills a row, column, or diagonal."""
    matches = board == player
    return bool(
        matches.all(axis=1).any()
        or matches.all(axis=0).any()
        or matches.diagonal().all()
        or np.fliplr(matches).diagonal().all()
    )


def play_game():
    board = np.zeros((3, 3), dtype=int)
    player = 1

    print("Tic Tac Toe | Two players")
    print("Choose an open square from 1 to 9. Enter Q to quit.")
    display_board(board)

    while True:
        move = input(f"Player {SYMBOLS[player]}, choose a square: ").strip()
        if move.lower() == "q":
            print("Game ended.")
            return
        if len(move) != 1 or move not in "123456789":
            print("Enter a number from 1 to 9.")
            continue

        row, column = divmod(int(move) - 1, 3)
        if board[row, column] != 0:
            print("That square is already taken. Choose another.")
            continue

        board[row, column] = player
        display_board(board)

        if has_won(board, player):
            print(f"Player {SYMBOLS[player]} wins!")
            return
        if board.all():
            print("It's a draw!")
            return
        player = 3 - player


if __name__ == "__main__":
    try:
        play_game()
    except (EOFError, KeyboardInterrupt):
        print("\nGame ended.")
