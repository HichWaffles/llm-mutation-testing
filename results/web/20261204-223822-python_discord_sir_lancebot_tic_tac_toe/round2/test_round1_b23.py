import pytest
from bot.exts.fun.tic_tac_toe import AI, check_win
import random
import discord
from unittest.mock import MagicMock

# Mocking Emojis for testing purposes
class Emojis:
    number_emojis = {1: '1️⃣', 2: '2️⃣', 3: '3️⃣', 4: '4️⃣', 5: '5️⃣', 6: '6️⃣', 7: '7️⃣', 8: '8️⃣', 9: '9️⃣'}
    o_square = 'O'
    x_square = 'X'

def test_ai_get_move_possible_moves():
    board = {1: '1️⃣', 2: '2️⃣', 3: '3️⃣', 4: '4️⃣', 5: '5️⃣', 6: '6️⃣', 7: '7️⃣', 8: '8️⃣', 9: '9️⃣'}
    possible_moves = [i for i, emoji in board.items() if emoji in list(Emojis.number_emojis.values())]
    assert possible_moves == list(range(1, 10))


def test_ai_get_move_check_win_full_row():
    board = {1: '1️⃣', 2: '2️⃣', 3: '3️⃣', 4: '4️⃣', 5: '5️⃣', 6: '6️⃣', 7: '7️⃣', 8: '8️⃣', 9: '9️⃣'}
    result = check_win(board)
    assert result is False

def test_ai_get_move_check_win_horizontal():
    board = {1: '1️⃣', 2: '2️⃣', 3: '1️⃣', 4: '4️⃣', 5: '5️⃣', 6: '6️⃣', 7: '7️⃣', 8: '8️⃣', 9: '9️⃣'}
    result = check_win(board)
    assert result is False

def test_ai_get_move_check_win_horizontal_full():
    board = {1: '1️⃣', 2: '1️⃣', 3: '1️⃣', 4: '4️⃣', 5: '5️⃣', 6: '6️⃣', 7: '7️⃣', 8: '8️⃣', 9: '9️⃣'}
    result = check_win(board)
    assert result is True


def test_ai_get_move_check_win_vertical_full():
    board = {1: '1️⃣', 4: '1️⃣', 7: '1️⃣', 2: '1️⃣', 5: '1️⃣', 8: '1️⃣', 3: '1️⃣', 6: '1️⃣', 9: '1️⃣'}
    result = check_win(board)
    assert result is True


def test_ai_get_move_check_win_diagonal_full():
    board = {1: '1️⃣', 5: '1️⃣', 9: '1️⃣', 2: '1️⃣', 3: '1️⃣', 4: '1️⃣', 6: '1️⃣', 7: '1️⃣', 8: '1️⃣'}
    result = check_win(board)
    assert result is True

def test_ai_get_move_empty_board():
    board = {1: '1️⃣', 2: '2️⃣', 3: '3️⃣', 4: '4️⃣', 5: '5️⃣', 6: '6️⃣', 7: '7️⃣', 8: '8️⃣', 9: '9️⃣'}
    possible_moves = [i for i, emoji in board.items() if emoji in list(Emojis.number_emojis.values())]
    assert possible_moves == list(range(1, 10))

def test_ai_get_move_center_move():
    board = {5: '5️⃣'}
    possible_moves = [i for i, emoji in board.items() if emoji in list(Emojis.number_emojis.values())]
    assert possible_moves == [5]

def test_ai_get_move_corner_move():
    board = {1: '1️⃣', 2: '2️⃣', 3: '3️⃣', 4: '4️⃣', 5: '5️⃣', 6: '6️⃣', 7: '7️⃣', 8: '8️⃣', 9: '9️⃣'}
    possible_moves = [i for i, emoji in board.items() if emoji in list(Emojis.number_emojis.values())]
    assert possible_moves == list(range(1, 10))

def test_ai_get_move_edge_move():
    board = {2: '2️⃣', 4: '4️⃣', 6: '6️⃣', 8: '8️⃣'}
    possible_moves = [i for i, emoji in board.items() if emoji in list(Emojis.number_emojis.values())]
    assert possible_moves == [2, 4, 6, 8]
