import pytest
from bot.exts.fun.tic_tac_toe import check_win

def test_check_win_horizontal_X():
    board = {1: 'X', 2: 'X', 3: 'X', 4: 'O', 5: 'O', 6: 'O', 7: 'O', 8: 'O', 9: 'O'}
    assert check_win(board) == True

def test_check_win_horizontal_X_4_5_6():
    board = {4: 'X', 5: 'X', 6: 'X', 1: 'O', 2: 'O', 3: 'O', 7: 'O', 8: 'O', 9: 'O'}
    assert check_win(board) == True

def test_check_win_horizontal_X_7_8_9():
    board = {7: 'X', 8: 'X', 9: 'X', 1: 'O', 2: 'O', 3: 'O', 4: 'O', 5: 'O', 6: 'O'}
    assert check_win(board) == True

def test_check_win_vertical_X_1_4_7():
    board = {1: 'X', 4: 'X', 7: 'X', 2: 'O', 3: 'O', 5: 'O', 6: 'O', 8: 'O', 9: 'O'}
    assert check_win(board) == True

def test_check_win_vertical_X_2_5_8():
    board = {2: 'X', 5: 'X', 8: 'X', 1: 'O', 3: 'O', 4: 'O', 6: 'O', 7: 'O', 9: 'O'}
    assert check_win(board) == True

def test_check_win_vertical_X_3_6_9():
    board = {3: 'X', 6: 'X', 9: 'X', 1: 'O', 2: 'O', 4: 'O', 5: 'O', 7: 'O', 8: 'O'}
    assert check_win(board) == True

def test_check_win_diagonal_X_1_5_9():
    board = {1: 'X', 5: 'X', 9: 'X', 2: 'O', 3: 'O', 4: 'O', 6: 'O', 7: 'O', 8: 'O'}
    assert check_win(board) == True

def test_check_win_diagonal_X_3_5_7():
    board = {3: 'X', 5: 'X', 7: 'X', 1: 'O', 2: 'O', 4: 'O', 6: 'O', 8: 'O', 9: 'O'}
    assert check_win(board) == True

def test_check_win_vertical_O_1_4_7():
    board = {1: 'O', 4: 'O', 7: 'O', 2: 'X', 3: 'X', 5: 'X', 6: 'X', 8: 'X', 9: 'X'}
    assert check_win(board) == True

def test_check_win_horizontal_O_1_2_3():
    board = {1: 'O', 2: 'O', 3: 'O', 4: 'X', 5: 'X', 6: 'X', 7: 'X', 8: 'X', 9: 'X'}
    assert check_win(board) == True

def test_check_win_horizontal_O_4_5_6():
    board = {4: 'O', 5: 'O', 6: 'O', 1: 'X', 2: 'X', 3: 'X', 7: 'X', 8: 'X', 9: 'X'}
    assert check_win(board) == True

def test_check_win_horizontal_O_7_8_9():
    board = {7: 'O', 8: 'O', 9: 'O', 1: 'X', 2: 'X', 3: 'X', 4: 'X', 5: 'X', 6: 'X'}
    assert check_win(board) == True

def test_check_win_all_positions_are_X():
    board = {1: 'X', 2: 'X', 3: 'X', 4: 'X', 5: 'X', 6: 'X', 7: 'X', 8: 'X', 9: 'X'}
    assert check_win(board) == True

def test_check_win_all_positions_are_O():
    board = {1: 'O', 2: 'O', 3: 'O', 4: 'O', 5: 'O', 6: 'O', 7: 'O', 8: 'O', 9: 'O'}
    assert check_win(board) == True

def test_check_win_no_win():
    board = {1: 'X', 2: 'O', 3: 'X', 4: 'O', 5: 'X', 6: 'O', 7: 'O', 8: 'X', 9: 'O'}
    assert check_win(board) == False
