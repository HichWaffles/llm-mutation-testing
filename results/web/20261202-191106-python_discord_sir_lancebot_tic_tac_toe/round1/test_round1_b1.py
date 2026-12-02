import pytest
from bot.exts.fun.tic_tac_toe import check_win


def test_check_win_horizontal_win():
    board = {1: 'X', 2: 'X', 3: 'X', 4: 'O', 5: 'O', 6: 'O', 7: 'O', 8: 'O', 9: 'O'}
    assert check_win(board) is True

def test_check_win_horizontal_win_2():
    board = {4: 'X', 5: 'X', 6: 'X', 1: 'O', 2: 'O', 3: 'O', 7: 'O', 8: 'O', 9: 'O'}
    assert check_win(board) is True

def test_check_win_horizontal_win_3():
    board = {7: 'X', 8: 'X', 9: 'X', 1: 'O', 2: 'O', 3: 'O', 4: 'O', 5: 'O', 6: 'O'}
    assert check_win(board) is True

def test_check_win_vertical_win():
    board = {1: 'X', 4: 'X', 7: 'X', 2: 'O', 5: 'O', 8: 'O', 3: 'O', 6: 'O', 9: 'O'}
    assert check_win(board) is True

def test_check_win_vertical_win_2():
    board = {2: 'X', 5: 'X', 8: 'X', 1: 'O', 4: 'O', 7: 'O', 3: 'O', 6: 'O', 9: 'O'}
    assert check_win(board) is True

def test_check_win_vertical_win_3():
    board = {3: 'X', 6: 'X', 9: 'X', 1: 'O', 4: 'O', 7: 'O', 2: 'O', 5: 'O', 8: 'O'}
    assert check_win(board) is True

def test_check_win_diagonal_win_1():
    board = {1: 'X', 5: 'X', 9: 'X', 2: 'O', 3: 'O', 4: 'O', 6: 'O', 7: 'O', 8: 'O'}
    assert check_win(board) is True

def test_check_win_diagonal_win_2():
    board = {3: 'X', 5: 'X', 7: 'X', 1: 'O', 2: 'O', 4: 'O', 6: 'O', 8: 'O', 9: 'O'}
    assert check_win(board) is True

def test_check_win_no_win():
    board = {1: 'X', 2: 'O', 3: 'X', 4: 'O', 5: 'X', 6: 'O', 7: 'O', 8: 'X', 9: 'O'}
    assert check_win(board) is False
