import pytest
from bot.exts.fun.tic_tac_toe import Game, check_win, Player
from unittest.mock import AsyncMock, Mock, MagicMock
import discord
import asyncio
from unittest.mock import patch

# Mocking the Context and Message objects
class Context:
    def __init__(self):
        self.bot = MagicMock()
        self.send = AsyncMock()
        self.edit = AsyncMock()
        self.clear_reaction = AsyncMock()
        self.clear_reactions = AsyncMock()
        self.message = MagicMock(id=123)
        self.reactions = []

class Emojis:
    number_emojis = {1: "1️⃣", 2: "2️⃣", 3: "3️⃣", 4: "4️⃣", 5: "5️⃣", 6: "6️⃣", 7: "7️⃣", 8: "8️⃣", 9: "9️⃣"}

class Board:
    def __init__(self):
        self.board = {i: None for i in range(1, 10)}
        self._positions = list(range(1, 10))

    def format_board(self):
        return "Board state"

# Mock User class with id attribute
class MockUser:
    def __init__(self, id):
        self.id = id




def test_check_win_all_x():
    board = {i: "X" for i in range(1, 10)}
    assert check_win(board) is True

def test_check_win_horizontal_x_row_1_2_3():
    board = {1: "X", 2: "X", 3: "X", 4: "O", 5: "O", 6: "O", 7: "O", 8: "O", 9: "O"}
    assert check_win(board) is True

def test_check_win_vertical_x_column_1_4_7():
    board = {1: "X", 4: "X", 7: "X", 2: "O", 3: "O", 6: "O", 5: "O", 8: "O", 9: "O"}
    assert check_win(board) is True

def test_check_win_diagonal_top_left_to_bottom_right():
    board = {1: "X", 5: "X", 9: "X", 2: "O", 3: "O", 4: "O", 6: "O", 7: "O", 8: "O"}
    assert check_win(board) is True

def test_check_win_diagonal_top_right_to_bottom_left():
    board = {2: "X", 5: "X", 8: "X", 1: "O", 3: "O", 4: "O", 6: "O", 7: "O", 9: "O"}
    assert check_win(board) is True

def test_game_play_with_board_update():
    ctx = Context()
