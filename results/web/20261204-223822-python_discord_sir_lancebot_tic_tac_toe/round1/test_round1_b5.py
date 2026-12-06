import pytest
from bot.exts.fun.tic_tac_toe import check_win









def test_check_win_all_positions_are_X():
    board = {1: 'X', 2: 'X', 3: 'X', 4: 'X', 5: 'X', 6: 'X', 7: 'X', 8: 'X', 9: 'X'}
    assert check_win(board) is True
