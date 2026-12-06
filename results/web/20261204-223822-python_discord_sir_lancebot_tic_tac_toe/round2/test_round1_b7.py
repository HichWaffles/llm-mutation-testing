import pytest
from bot.exts.fun.tic_tac_toe import check_win

def test_check_win_horizontal_row_X():
    board = {1: 'X', 2: 'X', 3: 'X', 4: ' ', 5: ' ', 6: ' ', 7: ' ', 8: ' ', 9: ' '}
    assert check_win(board) == True

def test_check_win_horizontal_row_O():
    board = {1: 'O', 2: 'O', 3: 'O', 4: ' ', 5: ' ', 6: ' ', 7: ' ', 8: ' ', 9: ' '}
    assert check_win(board) == True

