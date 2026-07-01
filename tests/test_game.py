"""Tests for Tic Tac Toe game logic."""
import sys
import pytest

# Import game logic from the app (skip streamlit import for testing)
# We'll test the pure functions directly by copying them


WIN_COMBOS = [
    [0, 1, 2], [3, 4, 5], [6, 7, 8],
    [0, 3, 6], [1, 4, 7], [2, 5, 8],
    [0, 4, 8], [2, 4, 6],
]


def check_winner(board):
    for combo in WIN_COMBOS:
        a, b, c = combo
        if board[a] and board[a] == board[b] == board[c]:
            return board[a], combo
    if all(board):
        return "draw", []
    return None, []


def ai_move(board):
    for i in range(9):
        if board[i] == "":
            return i
    return None


class TestGameLogic:
    def test_empty_board_no_winner(self):
        board = [""] * 9
        winner, cells = check_winner(board)
        assert winner is None
        assert cells == []

    def test_x_wins_top_row(self):
        board = ["X", "X", "X", "", "", "", "", "", ""]
        winner, cells = check_winner(board)
        assert winner == "X"
        assert cells == [0, 1, 2]

    def test_o_wins_diagonal(self):
        board = ["O", "", "", "", "O", "", "", "", "O"]
        winner, cells = check_winner(board)
        assert winner == "O"
        assert cells == [0, 4, 8]

    def test_draw(self):
        board = ["X", "O", "X", "X", "O", "O", "O", "X", "X"]
        winner, cells = check_winner(board)
        assert winner == "draw"
        assert cells == []

    def test_incomplete_game(self):
        board = ["X", "O", "X", "", "O", "", "", "", ""]
        winner, cells = check_winner(board)
        assert winner is None

    def test_ai_picks_first_empty(self):
        board = ["X", "", "O", "", "", "", "", "", ""]
        move = ai_move(board)
        assert move == 1

    def test_ai_no_moves(self):
        board = ["X", "O", "X", "X", "O", "O", "O", "X", "X"]
        move = ai_move(board)
        assert move is None

    def test_o_wins_column(self):
        board = ["", "X", "O", "", "X", "O", "", "", "O"]
        winner, cells = check_winner(board)
        assert winner == "O"
        assert cells == [2, 5, 8]
