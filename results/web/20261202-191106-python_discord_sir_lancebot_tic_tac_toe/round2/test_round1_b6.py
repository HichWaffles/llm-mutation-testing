import pytest
from bot.exts.fun.tic_tac_toe import check_win


def test_check_win_vertical_o_column_2_5_8_with_all_positions():
    # Test case where board[2], board[5], board[8] are 'O'
    board = {
        1: 'O',
        2: 'O',
        3: 'O',
        4: 'O',
        5: 'O',
        6: 'O',
        7: 'O',
        8: 'O',
        9: 'O'
    }
    result = check_win(board)
    assert result  # All positions are 'O', so any line should be a win

def test_check_win_horizontal_x_row_1_2_3():
    board = {
        1: 'X',
        2: 'X',
        3: 'X',
        4: ' ',
        5: ' ',
        6: ' ',
        7: ' ',
        8: ' ',
        9: ' '
    }
    result = check_win(board)
    assert result  # Horizontal row 1-3 is 'X', 'X', 'X' which is a win

def test_check_win_horizontal_x_row_4_5_6():
    board = {
        1: ' ',
        2: ' ',
        3: ' ',
        4: 'X',
        5: 'X',
        6: 'X',
        7: ' ',
        8: ' ',
        9: ' '
    }
    result = check_win(board)
    assert result  # Horizontal row 4-6 is 'X', 'X', 'X' which is a win

def test_check_win_horizontal_x_row_7_8_9():
    board = {
        1: ' ',
        2: ' ',
        3: ' ',
        4: ' ',
        5: ' ',
        6: ' ',
        7: 'X',
        8: 'X',
        9: 'X'
    }
    result = check_win(board)
    assert result  # Horizontal row 7-9 is 'X', 'X', 'X' which is a win

def test_check_win_vertical_x_column_1_4_7():
    board = {
        1: 'X',
        4: 'X',
        7: 'X',
        2: ' ',
        3: ' ',
        5: ' ',
        6: ' ',
        8: ' ',
        9: ' '
    }
    result = check_win(board)
    assert result  # Vertical column 1,4,7 is 'X', 'X', 'X' which is a win

def test_check_win_vertical_x_column_2_5_8():
    board = {
        2: 'X',
        5: 'X',
        8: 'X',
        1: ' ',
        3: ' ',
        4: ' ',
        6: ' ',
        7: ' ',
        9: ' '
    }
    result = check_win(board)
    assert result  # Vertical column 2,5,8 is 'X', 'X', 'X' which is a win

def test_check_win_vertical_x_column_3_6_9():
    board = {
        3: 'X',
        6: 'X',
        9: 'X',
        1: ' ',
        2: ' ',
        4: ' ',
        5: ' ',
        7: ' ',
        8: ' '
    }
    result = check_win(board)
    assert result  # Vertical column 3,6,9 is 'X', 'X', 'X' which is a win

def test_check_win_diagonal_x_top_left_to_bottom_right():
    board = {
        1: 'X',
        5: 'X',
        9: 'X',
        2: ' ',
        3: ' ',
        4: ' ',
        6: ' ',
        7: ' ',
        8: ' '
    }
    result = check_win(board)
    assert result  # Diagonal 1,5,9 is 'X', 'X', 'X' which is a win

def test_check_win_diagonal_x_top_right_to_bottom_left():
    board = {
        3: 'X',
        5: 'X',
        7: 'X',
        1: ' ',
        2: ' ',
        4: ' ',
        6: ' ',
        8: ' ',
        9: ' '
    }
    result = check_win(board)
    assert result  # Diagonal 3,5,7 is 'X', 'X', 'X' which is a win



def test_check_win_one_player_win():
    board = {
        1: 'X',
        2: 'X',
        3: 'X',
        4: ' ',
        5: ' ',
        6: ' ',
        7: ' ',
        8: ' ',
        9: ' '
    }
    result = check_win(board)
    assert result  # Horizontal row 1-3 is 'X', 'X', 'X' which is a win
