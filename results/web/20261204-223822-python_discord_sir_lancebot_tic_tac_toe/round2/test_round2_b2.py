import pytest
from bot.exts.fun.tic_tac_toe import check_win
















def test_check_win_one_player_win():
    board = {1: 'X', 2: 'X', 3: 'X', 4: 'O', 5: 'O', 6: 'O', 7: 'O', 8: 'O', 9: 'O'}
    assert check_win(board)

def test_check_win_all_X():
    board = {1: 'X', 2: 'X', 3: 'X', 4: 'X', 5: 'X', 6: 'X', 7: 'X', 8: 'X', 9: 'X'}
    assert check_win(board)

def test_check_win_all_O():
    board = {1: 'O', 2: 'O', 3: 'O', 4: 'O', 5: 'O', 6: 'O', 7: 'O', 8: 'O', 9: 'O'}
    assert check_win(board)

def test_check_win_partial_board():
    board = {1: 'X', 2: 'X', 3: 'X', 4: 'X', 5: 'X', 6: 'X', 7: 'X', 8: 'X', 9: ' '}
    assert check_win(board)
