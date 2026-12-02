import pytest
from bot.exts.fun.tic_tac_toe import check_win









def test_check_win_all_o():
    board = {1: 'O', 2: 'O', 3: 'O', 4: 'O', 5: 'O', 6: 'O', 7: 'O', 8: 'O', 9: 'O'}
    assert check_win(board) is True



