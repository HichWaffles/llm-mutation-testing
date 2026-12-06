import pytest
from bot.exts.fun.tic_tac_toe import check_win

def test_check_win_vertical_1_4_7_all_X():
    board = {1: 'X', 4: 'X', 7: 'X', 2: 'O', 3: 'O', 5: 'O', 6: 'O', 8: 'O', 9: 'O'}
    assert check_win(board) is True

def test_check_win_vertical_1_4_7_all_O():
    board = {1: 'O', 4: 'O', 7: 'O', 2: 'X', 3: 'X', 5: 'X', 6: 'X', 8: 'X', 9: 'X'}
    assert check_win(board) is True

def test_check_win_vertical_2_5_8_all_X():
    board = {2: 'X', 5: 'X', 8: 'X', 1: 'O', 3: 'O', 4: 'O', 6: 'O', 7: 'O', 9: 'O'}
    assert check_win(board) is True

def test_check_win_vertical_2_5_8_all_O():
    board = {2: 'O', 5: 'O', 8: 'O', 1: 'X', 3: 'X', 4: 'X', 6: 'X', 7: 'X', 9: 'X'}
    assert check_win(board) is True

def test_check_win_vertical_3_6_9_all_X():
    board = {3: 'X', 6: 'X', 9: 'X', 1: 'O', 2: 'O', 4: 'O', 5: 'O', 7: 'O', 8: 'O'}
    assert check_win(board) is True

def test_check_win_vertical_3_6_9_all_O():
    board = {3: 'O', 6: 'O', 9: 'O', 1: 'X', 2: 'X', 4: 'X', 5: 'X', 7: 'X', 8: 'X'}
    assert check_win(board) is True

def test_check_win_horizontal_1_2_3_all_X():
    board = {1: 'X', 2: 'X', 3: 'X', 4: 'O', 5: 'O', 6: 'O', 7: 'O', 8: 'O', 9: 'O'}
    assert check_win(board) is True

def test_check_win_horizontal_1_2_3_all_O():
    board = {1: 'O', 2: 'O', 3: 'O', 4: 'X', 5: 'X', 6: 'X', 7: 'X', 8: 'X', 9: 'X'}
    assert check_win(board) is True

def test_check_win_horizontal_4_5_6_all_X():
    board = {4: 'X', 5: 'X', 6: 'X', 1: 'O', 2: 'O', 3: 'O', 7: 'O', 8: 'O', 9: 'O'}
    assert check_win(board) is True

def test_check_win_horizontal_4_5_6_all_O():
    board = {4: 'O', 5: 'O', 6: 'O', 1: 'X', 2: 'X', 3: 'X', 7: 'X', 8: 'X', 9: 'X'}
    assert check_win(board) is True

def test_check_win_horizontal_7_8_9_all_X():
    board = {7: 'X', 8: 'X', 9: 'X', 1: 'O', 2: 'O', 3: 'O', 4: 'O', 5: 'O', 6: 'O'}
    assert check_win(board) is True

def test_check_win_horizontal_7_8_9_all_O():
    board = {7: 'O', 8: 'O', 9: 'O', 1: 'X', 2: 'X', 3: 'X', 4: 'X', 5: 'X', 6: 'X'}
    assert check_win(board) is True

def test_check_win_diagonal_1_5_9_all_X():
    board = {1: 'X', 5: 'X', 9: 'X', 2: 'O', 3: 'O', 4: 'O', 6: 'O', 7: 'O', 8: 'O'}
    assert check_win(board) is True

def test_check_win_diagonal_1_5_9_all_O():
    board = {1: 'O', 5: 'O', 9: 'O', 2: 'X', 3: 'X', 4: 'X', 6: 'X', 7: 'X', 8: 'X'}
    assert check_win(board) is True

def test_check_win_diagonal_3_5_7_all_X():
    board = {3: 'X', 5: 'X', 7: 'X', 1: 'O', 2: 'O', 4: 'O', 6: 'O', 8: 'O', 9: 'O'}
    assert check_win(board) is True

def test_check_win_diagonal_3_5_7_all_O():
    board = {3: 'O', 5: 'O', 7: 'O', 1: 'X', 2: 'X', 4: 'X', 6: 'X', 8: 'X', 9: 'X'}
    assert check_win(board) is True

def test_check_win_no_win():
    board = {1: 'X', 2: 'O', 3: 'X', 4: 'O', 5: 'X', 6: 'O', 7: 'X', 8: 'O', 9: 'X'}
    assert check_win(board) is True

def test_check_win_all_positions_are_X():
    board = {1: 'X', 2: 'X', 3: 'X', 4: 'X', 5: 'X', 6: 'X', 7: 'X', 8: 'X', 9: 'X'}
    assert check_win(board) is True

def test_check_win_all_positions_are_O():
    board = {1: 'O', 2: 'O', 3: 'O', 4: 'O', 5: 'O', 6: 'O', 7: 'O', 8: 'O', 9: 'O'}
    assert check_win(board) is True
