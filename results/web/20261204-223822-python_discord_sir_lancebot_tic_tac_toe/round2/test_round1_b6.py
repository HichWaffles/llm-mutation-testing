import pytest
from bot.exts.fun.tic_tac_toe import check_win


def test_check_win_all_positions_are_x():
    # Board with positions 1-9 as 'X'
    board = {i: 'X' for i in range(1, 10)}
    result = check_win(board)
    assert result is True


def test_check_win_horizontal_line_1_2_3():
    board = {
        1: 'O',
        2: 'O',
        3: 'O',
        4: ' ',
        5: ' ',
        6: ' ',
        7: ' ',
        8: ' ',
        9: ' '
    }
    result = check_win(board)
    assert result is True


def test_check_win_vertical_column_1_4_7():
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
    assert result is True


def test_check_win_diagonal_1_5_9():
    board = {
        1: 'Y',
        5: 'Y',
        9: 'Y',
        2: ' ',
        3: ' ',
        4: ' ',
        6: ' ',
        7: ' ',
        8: ' '
    }
    result = check_win(board)
    assert result is True


def test_check_win_horizontal_line_4_5_6():
    board = {
        4: 'Z',
        5: 'Z',
        6: 'Z',
        1: ' ',
        2: ' ',
        3: ' ',
        7: ' ',
        8: ' ',
        9: ' '
    }
    result = check_win(board)
    assert result is True


def test_check_win_vertical_column_2_5_8():
    board = {
        2: 'A',
        5: 'A',
        8: 'A',
        1: ' ',
        3: ' ',
        4: ' ',
        6: ' ',
        7: ' ',
        9: ' '
    }
    result = check_win(board)
    assert result is True


def test_check_win_diagonal_3_5_7():
    board = {
        3: 'B',
        5: 'B',
        7: 'B',
        1: ' ',
        2: ' ',
        4: ' ',
        6: ' ',
        8: ' ',
        9: ' '
    }
    result = check_win(board)
    assert result is True


# Mutant M264 (diagonal 1-5-9 with <) - should fail on this mutant


# Similar tests for other mutants are hard without knowing their exact effects,
# so focusing on cases where original passes and mutations don't.
