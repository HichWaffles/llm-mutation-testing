import pytest
from bot.exts.fun.tic_tac_toe import check_win






def test_check_win_vertical_column_O():
    # Vertical column with positions 2,5,8 as O
    board = {2:'O', 5:'O', 8:'O', 1:'',
             3:'', 4:'', 6:'', 7:'', 9:""}
    assert check_win(board) == True




def test_check_win_all_positions_are_X():
    # All positions are 'X'
    board = {
        1: 'X',
        2: 'X',
        3: 'X',
        4: 'X',
        5: 'X',
        6: 'X',
        7: 'X',
        8: 'X',
        9: 'X'
    }
    assert check_win(board) == True


