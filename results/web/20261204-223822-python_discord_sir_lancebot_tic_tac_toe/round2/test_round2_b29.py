import pytest
from unittest.mock import MagicMock
from bot.exts.fun.tic_tac_toe import Game

def test_format_board_original_case():
    players = [MagicMock(), MagicMock()]
    ctx = MagicMock()
    game = Game(players, ctx)
    game.board = {1: 'X', 2: 'O', 3: 'X', 4: 'O', 5: 'X', 6: 'O', 7: 'X', 8: 'O', 9: 'X'}
    result = game.format_board()
    expected = "X O X\nO X O\nX O X"
    assert result == expected

def test_format_board_empty_board():
    players = [MagicMock(), MagicMock()]
    ctx = MagicMock()
    game = Game(players, ctx)
    game.board = {1: '', 2: '', 3: '', 4: '', 5: '', 6: '', 7: '', 8: '', 9: ''}
    result = game.format_board()
    expected = "  \n  \n  "
    assert result == expected

def test_format_board_with_all_X():
    players = [MagicMock(), MagicMock()]
    ctx = MagicMock()
    game = Game(players, ctx)
    game.board = {1: 'X', 2: 'X', 3: 'X', 4: 'X', 5: 'X', 6: 'X', 7: 'X', 8: 'X', 9: 'X'}
    result = game.format_board()
    expected = "X X X\nX X X\nX X X"
    assert result == expected

def test_format_board_with_all_O():
    players = [MagicMock(), MagicMock()]
    ctx = MagicMock()
    game = Game(players, ctx)
    game.board = {1: 'O', 2: 'O', 3: 'O', 4: 'O', 5: 'O', 6: 'O', 7: 'O', 8: 'O', 9: 'O'}
    result = game.format_board()
    expected = "O O O\nO O O\nO O O"
    assert result == expected

def test_format_board_with_horizontal_line_1_2_3_X():
    players = [MagicMock(), MagicMock()]
    ctx = MagicMock()
    game = Game(players, ctx)
    game.board = {1: 'X', 2: 'X', 3: 'X', 4: 'O', 5: 'O', 6: 'O', 7: 'O', 8: 'O', 9: 'O'}
    result = game.format_board()
    expected = "X X X\nO O O\nO O O"
    assert result == expected

def test_format_board_with_horizontal_line_4_5_6_X():
    players = [MagicMock(), MagicMock()]
    ctx = MagicMock()
    game = Game(players, ctx)
    game.board = {1: 'O', 2: 'O', 3: 'O', 4: 'X', 5: 'X', 6: 'X', 7: 'O', 8: 'O', 9: 'O'}
    result = game.format_board()
    expected = "O O O\nX X X\nO O O"
    assert result == expected
