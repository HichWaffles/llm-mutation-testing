import pytest
from bot.exts.fun.tic_tac_toe import check_win


def test_check_win_all_x():
    """All positions are 'X' - any winning condition exists."""
    board = {i: "X" for i in range(1, 10)}
    assert check_win(board) == True


def test_check_win_horizontal_x_row_1_2_3():
    """Horizontal row 1-3 (positions 1, 2, 3) are 'X', others arbitrary."""
    board = {
        1: "X",
        2: "X",
        3: "X",
        4: "O",
        5: "O",
        6: "O",
        7: " ",
        8: " ",
        9: " "
    }
    assert check_win(board) == True


def test_check_win_horizontal_x_row_4_5_6():
    """Horizontal middle row (4-6) are 'X'."""
    board = {
        4: "X",
        5: "X",
        6: "X",
        1: "O",
        2: "O",
        3: "O",
        7: " ",
        8: " ",
        9: " "
    }
    assert check_win(board) == True


def test_check_win_horizontal_x_row_7_8_9():
    """Bottom row (7-9) are 'X'."""
    board = {
        7: "X",
        8: "X",
        9: "X",
        1: "O",
        2: "O",
        3: "O",
        4: " ",
        5: " ",
        6: " "
    }
    assert check_win(board) == True


def test_check_win_vertical_x_column_1_4_7():
    """Vertical column 1,4,7 are 'X'."""
    board = {
        1: "X",
        4: "X",
        7: "X",
        2: "O",
        3: "O",
        5: "O",
        6: "O",
        8: " ",
        9: " "
    }
    assert check_win(board) == True


def test_check_win_vertical_x_column_2_5_8():
    """Vertical column 2,5,8 are 'X'."""
    board = {
        2: "X",
        5: "X",
        8: "X",
        1: "O",
        3: "O",
        4: "O",
        6: "O",
        7: " ",
        9: " "
    }
    assert check_win(board) == True


def test_check_win_vertical_x_column_3_6_9():
    """Vertical column 3,6,9 are 'X'."""
    board = {
        3: "X",
        6: "X",
        9: "X",
        1: "O",
        2: "O",
        4: "O",
        5: "O",
        7: " ",
        8: " "
    }
    assert check_win(board) == True


def test_check_win_diagonal_top_left_to_bottom_right():
    """Diagonal (positions 1,5,9) are 'X'."""
    board = {
        1: "X",
        5: "X",
        9: "X",
        2: "O",
        3: "O",
        4: "O",
        6: "O",
        7: "O",
        8: "O"
    }
    assert check_win(board) == True


def test_check_win_diagonal_top_right_to_bottom_left():
    """Diagonal (positions 3,5,7) are 'X'."""
    board = {
        3: "X",
        5: "X",
        7: "X",
        1: "O",
        2: "O",
        4: "O",
        6: "O",
        8: "O",
        9: "O"
    }
    assert check_win(board) == True






def test_check_win_all_o():
    """All positions are 'O'. Any line will be all 'O's, so returns True."""
    board = {i: "O" for i in range(1, 10)}
    assert check_win(board) == True


def test_check_win_horizontal_o_row_1_2_3():
    """Horizontal row 1-3 (positions 1, 2, 3) are 'O'."""
    board = {
        1: "O",
        2: "O",
        3: "O",
        4: "X",
        5: "X",
        6: "X",
        7: " ",
        8: " ",
        9: " "
    }
    assert check_win(board) == True


def test_check_win_vertical_o_column_1_4_7():
    """Vertical column 1,4,7 are 'O'."""
    board = {
        1: "O",
        4: "O",
        7: "O",
        2: "X",
        3: "X",
        5: "X",
        6: "X",
        8: " ",
        9: " "
    }
    assert check_win(board) == True


