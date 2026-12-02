import pytest
from bot.exts.fun.tic_tac_toe import check_win

def test_m325_original_returns_true():
    board = {
        6: 'X',
        8: 'X',
        9: 'X',
        7: 'O',
        1: 'X',
        2: 'X',
        3: 'X',
        4: 'X',
        5: 'X',
    }
    assert check_win(board)
