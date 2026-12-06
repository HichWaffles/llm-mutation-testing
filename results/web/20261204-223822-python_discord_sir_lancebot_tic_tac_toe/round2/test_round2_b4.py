import pytest
from bot.exts.fun.tic_tac_toe import check_win


@pytest.mark.parametrize("board, expected", [
    # Horizontal line 1-2-3 all 'X'
    ({1:'X', 2:'X', 3:'X', 4:None, 5:None, 6:None, 7:None, 8:None, 9:None}, True),
    # Horizontal line 4-5-6 all 'X'
    ({1:None, 2:None, 3:None, 4:'X', 5:'X', 6:'X', 7:None, 8:None, 9:None}, True),
    # Horizontal line 7-8-9 all 'X'
    ({1:None, 2:None, 3:None, 4:None, 5:None, 6:None, 7:'X', 8:'X', 9:'X'}, True),
    # Vertical column 1-4-7 all 'X'
    ({1:'X', 2:None, 3:None, 4:'X', 5:None, 6:None, 7:'X', 8:None, 9:None}, True),
    # Vertical column 2-5-8 all 'X'
    ({1:None, 2:'X', 3:None, 4:None, 5:'X', 6:None, 7:None, 8:'X', 9:None}, True),
    # Vertical column 3-6-9 all 'X'
    ({1:None, 2:None, 3:'X', 4:None, 5:None, 6:'X', 7:None, 8:None, 9:'X'}, True),
    # Diagonal 1-5-9 all 'X'
    ({1:'X', 2:None, 3:None, 4:None, 5:'X', 6:None, 7:None, 8:None, 9:'X'}, True),
    # Diagonal 3-5-7 all 'X'
    ({1:None, 2:None, 3:'X', 4:None, 5:'X', 6:None, 7:'X', 8:None, 9:None}, True),
])
def test_check_win_known_wins(board, expected):
    assert check_win(board) == expected


@pytest.mark.parametrize("board, expected", [
    # Horizontal line 1-2-3 all 'O'
    ({1:'O', 2:'O', 3:'O', 4:None, 5:None, 6:None, 7:None, 8:None, 9:None}, True),
    # Horizontal line 4-5-6 all 'O'
    ({1:None, 2:None, 3:None, 4:'O', 5:'O', 6:'O', 7:None, 8:None, 9:None}, True),
    # Horizontal line 7-8-9 all 'O'
    ({1:None, 2:None, 3:None, 4:None, 5:None, 6:None, 7:'O', 8:'O', 9:'O'}, True),
    # Vertical column 1-4-7 all 'O'
    ({1:'O', 2:None, 3:None, 4:'O', 5:None, 6:None, 7:'O', 8:None, 9:None}, True),
    # Vertical column 2-5-8 all 'O'
    ({1:None, 2:'O', 3:None, 4:None, 5:'O', 6:None, 7:None, 8:'O', 9:None}, True),
    # Vertical column 3-6-9 all 'O'
    ({1:None, 2:None, 3:'O', 4:None, 5:None, 6:'O', 7:None, 8:None, 9:'O'}, True),
    # Diagonal 1-5-9 all 'O'
    ({1:'O', 2:None, 3:None, 4:None, 5:'O', 6:None, 7:None, 8:None, 9:'O'}, True),
    # Diagonal 3-5-7 all 'O'
    ({1:None, 2:None, 3:'O', 4:None, 5:'O', 6:None, 7:'O', 8:None, 9:None}, True),
])
def test_check_win_known_wins_O(board, expected):
    assert check_win(board) == expected
