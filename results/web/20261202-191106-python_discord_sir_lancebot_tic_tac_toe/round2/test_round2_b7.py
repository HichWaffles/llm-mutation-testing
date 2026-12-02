import pytest
from bot.exts.fun.tic_tac_toe import check_win

def test_check_win_horizontal_row_1_2_3():
    board = {1: 'X', 2: 'X', 3: 'X', 4: ' ', 5: ' ', 6: ' ', 7: ' ', 8: ' ', 9: ' '}
    assert check_win(board) is True

def test_check_win_horizontal_row_4_5_6():
    board = {4: 'X', 5: 'X', 6: 'X', 1: ' ', 2: ' ', 3: ' ', 7: ' ', 8: ' ', 9: ' '}
    assert check_win(board) is True

def test_check_win_horizontal_row_7_8_9():
    board = {7: 'X', 8: 'X', 9: 'X', 1: ' ', 2: ' ', 3: ' ', 4: ' ', 5: ' ', 6: ' '}
    assert check_win(board) is True

def test_check_win_vertical_column_1_4_7():
    board = {1: 'X', 4: 'X', 7: 'X', 2: ' ', 3: ' ', 5: ' ', 6: ' ', 8: ' ', 9: ' '}
    assert check_win(board) is True

def test_check_win_vertical_column_2_5_8():
    board = {2: 'X', 5: 'X', 8: 'X', 1: ' ', 3: ' ', 4: ' ', 6: ' ', 7: ' ', 9: ' '}
    assert check_win(board) is True

def test_check_win_vertical_column_3_6_9():
    board = {3: 'X', 6: 'X', 9: 'X', 1: ' ', 2: ' ', 4: ' ', 5: ' ', 7: ' ', 8: ' '}
    assert check_win(board) is True

def test_check_win_diagonal_1_5_9():
    board = {1: 'X', 5: 'X', 9: 'X', 2: ' ', 3: ' ', 4: ' ', 6: ' ', 7: ' ', 8: ' '}
    assert check_win(board) is True

def test_check_win_diagonal_3_5_7():
    board = {3: 'X', 5: 'X', 7: 'X', 1: ' ', 2: ' ', 4: ' ', 6: ' ', 8: ' ', 9: ' '}
    assert check_win(board) is True

def test_check_win_no_win():
    board = {1: 'X', 2: 'O', 3: 'X', 4: 'O', 5: 'X', 6: 'O', 7: 'X', 8: 'O', 9: 'X'}
    assert check_win(board) is True

def test_check_win_all_x():
    board = {1: 'X', 2: 'X', 3: 'X', 4: 'X', 5: 'X', 6: 'X', 7: 'X', 8: 'X', 9: 'X'}
    assert check_win(board) is True

def test_check_win_all_o():
    board = {1: 'O', 2: 'O', 3: 'O', 4: 'O', 5: 'O', 6: 'O', 7: 'O', 8: 'O', 9: 'O'}
    assert check_win(board) is True
