import pytest
from bot.exts.fun.tic_tac_toe import check_win

def test_check_win_horizontal_win_1():
    board = {1: 'X', 2: 'X', 3: 'X', 4: 'O', 5: 'O', 6: 'O', 7: 'O', 8: 'O', 9: 'O'}
    assert check_win(board) is True

def test_check_win_horizontal_win_2():
    board = {1: 'O', 2: 'X', 3: 'X', 4: 'X', 5: 'X', 6: 'X', 7: 'O', 8: 'O', 9: 'O'}
    assert check_win(board) is True

def test_check_win_horizontal_win_3():
    board = {1: 'O', 2: 'O', 3: 'X', 4: 'O', 5: 'O', 6: 'X', 7: 'O', 8: 'O', 9: 'X'}
    assert check_win(board) is True

def test_check_win_vertical_win_1():
    board = {1: 'X', 2: 'O', 3: 'O', 4: 'X', 5: 'O', 6: 'O', 7: 'X', 8: 'O', 9: 'O'}
    assert check_win(board) is True

def test_check_win_vertical_win_2():
    board = {1: 'O', 2: 'X', 3: 'O', 4: 'O', 5: 'X', 6: 'O', 7: 'O', 8: 'X', 9: 'O'}
    assert check_win(board) is True

def test_check_win_vertical_win_3():
    board = {1: 'O', 2: 'O', 3: 'X', 4: 'O', 5: 'O', 6: 'X', 7: 'O', 8: 'O', 9: 'X'}
    assert check_win(board) is True

def test_check_win_diagonal_win_1():
    board = {1: 'X', 2: 'O', 3: 'O', 4: 'O', 5: 'X', 6: 'O', 7: 'O', 8: 'O', 9: 'X'}
    assert check_win(board) is True

def test_check_win_diagonal_win_2():
    board = {1: 'O', 2: 'O', 3: 'X', 4: 'O', 5: 'X', 6: 'O', 7: 'X', 8: 'O', 9: 'O'}
    assert check_win(board) is True


def test_check_win_all_x():
    board = {1: 'X', 2: 'X', 3: 'X', 4: 'X', 5: 'X', 6: 'X', 7: 'X', 8: 'X', 9: 'X'}
    assert check_win(board) is True

def test_check_win_horizontal_x_row_1_2_3():
    board = {1: 'X', 2: 'X', 3: 'X', 4: 'O', 5: 'O', 6: 'O', 7: 'O', 8: 'O', 9: 'O'}
    assert check_win(board) is True

def test_check_win_horizontal_x_row_4_5_6():
    board = {1: 'O', 2: 'O', 3: 'O', 4: 'X', 5: 'X', 6: 'X', 7: 'O', 8: 'O', 9: 'O'}
    assert check_win(board) is True

def test_check_win_horizontal_x_row_7_8_9():
    board = {1: 'O', 2: 'O', 3: 'O', 4: 'O', 5: 'O', 6: 'O', 7: 'X', 8: 'X', 9: 'X'}
    assert check_win(board) is True

def test_check_win_vertical_x_column_1_4_7():
    board = {1: 'X', 2: 'O', 3: 'O', 4: 'X', 5: 'O', 6: 'O', 7: 'X', 8: 'O', 9: 'O'}
    assert check_win(board) is True
