"""Streamlit frontend for two-player Tic Tac Toe."""

import numpy as np
import streamlit as st

from hello import SYMBOLS, has_won


def reset_game():
    st.session_state.board = np.zeros((3, 3), dtype=int)
    st.session_state.player = 1
    st.session_state.winner = 0


def play_square(row, column):
    board = st.session_state.board
    if board[row, column] or st.session_state.winner or board.all():
        return

    player = st.session_state.player
    board[row, column] = player
    if has_won(board, player):
        st.session_state.winner = player
    else:
        st.session_state.player = 3 - player


st.set_page_config(page_title="Tic Tac Toe")

if "board" not in st.session_state:
    reset_game()

board = st.session_state.board
winner = st.session_state.winner
draw = not winner and board.all()

st.html("""
    <style>
    .st-key-game_board button {
        aspect-ratio: 1;
        border-radius: 16px;
    }
    .st-key-game_board button p {
        font-size: clamp(1.25rem, 5vw, 2.25rem);
        font-weight: 700;
    }
    .st-key-game_board button:disabled strong {
        color: var(--st-text-color, inherit);
    }
    </style>
""")

with st.container(horizontal_alignment="center"):
    with st.container(width=420):
        st.title("Tic Tac Toe")
        st.caption("Two players · Take turns picking an open square")

        if winner:
            st.success(f"Player {SYMBOLS[winner]} wins!")
        elif draw:
            st.info("It's a draw!")
        else:
            st.info(f"Player {SYMBOLS[st.session_state.player]}'s turn")

        with st.container(key="game_board"):
            for row in range(3):
                for column, cell in enumerate(st.columns(3, gap="small")):
                    value = board[row, column]
                    square = row * 3 + column + 1
                    cell.button(
                        f"**{SYMBOLS[value]}**" if value else str(square),
                        key=f"square_{square}",
                        width="stretch",
                        disabled=bool(value or winner or draw),
                        on_click=play_square,
                        args=(row, column),
                    )

        st.button("New game", type="primary", on_click=reset_game)
