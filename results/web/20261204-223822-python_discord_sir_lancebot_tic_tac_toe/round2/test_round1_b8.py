import pytest
from bot.exts.fun.tic_tac_toe import check_win

def test_check_win_horizontal_row_1_2_3_X():
    board = {1: 'X', 2: 'X', 3: 'X', 4: ' ', 5: ' ', 6: ' ', 7: ' ', 8: ' ', 9: ' '}
    assert check_win(board) == True

def test_check_win_horizontal_row_4_5_6_X():
    board = {4: 'X', 5: 'X', 6: 'X', 1: ' ', 2: ' ', 3: ' ', 7: ' ', 8: ' ', 9: ' '}
    assert check_win(board) == True

def test_check_win_horizontal_row_7_8_9_X():
    board = {7: 'X', 8: 'X', 9: 'X', 1: ' ', 2: ' ', 3: ' ', 4: ' ', 5: ' ', 6: ' '}
    assert check_win(board) == True

def test_check_win_vertical_column_1_4_7_X():
    board = {1: 'X', 4: 'X', 7: 'X', 2: ' ', 3: ' ', 5: ' ', 6: ' ', 8: ' ', 9: ' '}
    assert check_win(board) == True

def test_check_win_vertical_column_2_5_8_X():
    board = {2: 'X', 5: 'X', 8: 'X', 1: ' ', 3: ' ', 4: ' ', 6: ' ', 7: ' ', 9: ' '}
    assert check_win(board) == True
