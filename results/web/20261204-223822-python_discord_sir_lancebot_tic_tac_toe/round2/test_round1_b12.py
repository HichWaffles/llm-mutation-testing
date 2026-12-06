import pytest
from bot.exts.fun.tic_tac_toe import check_win

def test_check_win_horizontal_X():
    board = {1: 'X', 2: 'X', 3: 'X', 4: ' ', 5: ' ', 6: ' ', 7: ' ', 8: ' ', 9: ' '}
    assert check_win(board) is True

def test_check_win_horizontal_X_middle():
    board = {4: 'X', 5: 'X', 6: 'X', 1: ' ', 2: ' ', 3: ' ', 7: ' ', 8: ' ', 9: ' '}
    assert check_win(board) is True

def test_check_win_horizontal_X_last():
    board = {7: 'X', 8: 'X', 9: 'X', 1: ' ', 2: ' ', 3: ' ', 4: ' ', 5: ' ', 6: ' '}
    assert check_win(board) is True

def test_check_win_vertical_column_X():
    board = {1: 'X', 4: 'X', 7: 'X', 2: ' ', 3: ' ', 5: ' ', 6: ' ', 8: ' ', 9: ' '}
    assert check_win(board) is True

def test_check_win_vertical_column_X_middle():
    board = {2: 'X', 5: 'X', 8: 'X', 1: ' ', 3: ' ', 4: ' ', 6: ' ', 7: ' ', 9: ' '}
    assert check_win(board) is True

def test_check_win_vertical_column_X_last():
    board = {3: 'X', 6: 'X', 9: 'X', 1: ' ', 2: ' ', 4: ' ', 5: ' ', 7: ' ', 8: ' '}
    assert check_win(board) is True

def test_check_win_diagonal_X_left():
    board = {1: 'X', 5: 'X', 9: 'X', 2: ' ', 3: ' ', 4: ' ', 6: ' ', 7: ' ', 8: ' '}
    assert check_win(board) is True

def test_check_win_diagonal_X_right():
    board = {3: 'X', 5: 'X', 7: 'X', 1: ' ', 2: ' ', 4: ' ', 6: ' ', 8: ' ', 9: ' '}
    assert check_win(board) is True

def test_check_win_horizontal_O():
    board = {1: 'O', 2: 'O', 3: 'O', 4: ' ', 5: ' ', 6: ' ', 7: ' ', 8: ' ', 9: ' '}
    assert check_win(board) is True
