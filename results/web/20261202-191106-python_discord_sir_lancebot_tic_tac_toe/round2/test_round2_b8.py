import pytest
from bot.exts.fun.tic_tac_toe import check_win


def test_check_horizontal_row_1():
    # Board: positions 1,2,3 are X
    board = {
        1: "X",
        2: "X",
        3: "X",
        4: "",
        5: "",
        6: "",
        7: "",
        8: "",
        9: ""
    }
    result = check_win(board)
    assert result is True


def test_check_horizontal_row_2():
    # Board: positions 4,5,6 are X
    board = {
        1: "",
        2: "",
        3: "",
        4: "X",
        5: "X",
        6: "X",
        7: "",
        8: "",
        9: ""
    }
    result = check_win(board)
    assert result is True


def test_check_horizontal_row_3():
    # Board: positions 7,8,9 are X
    board = {
        1: "",
        2: "",
        3: "",
        4: "",
        5: "",
        6: "",
        7: "X",
        8: "X",
        9: "X"
    }
    result = check_win(board)
    assert result is True


def test_check_vertical_column_1():
    # Board: positions 1,4,7 are X
    board = {
        1: "X",
        2: "",
        3: "",
        4: "X",
        5: "",
        6: "",
        7: "X",
        8: "",
        9: ""
    }
    result = check_win(board)
    assert result is True


def test_check_vertical_column_2():
    # Board: positions 2,5,8 are X
    board = {
        1: "",
        2: "X",
        3: "",
        4: "",
        5: "X",
        6: "",
        7: "",
        8: "X",
        9: ""
    }
    result = check_win(board)
    assert result is True


def test_check_vertical_column_3():
    # Board: positions 3,6,9 are X
    board = {
        1: "",
        2: "",
        3: "X",
        4: "",
        5: "",
        6: "X",
        7: "",
        8: "",
        9: "X"
    }
    result = check_win(board)
    assert result is True


def test_check_diagonal_top_left_to_bottom_right():
    # Board: positions 1,5,9 are X
    board = {
        1: "X",
        2: "",
        3: "",
        4: "",
        5: "X",
        6: "",
        7: "",
        8: "",
        9: "X"
    }
    result = check_win(board)
    assert result is True


def test_check_diagonal_top_right_to_bottom_left():
    # Board: positions 3,5,7 are X
    board = {
        1: "",
        2: "",
        3: "X",
        4: "",
        5: "X",
        6: "",
        7: "X",
        8: "",
        9: ""
    }
    result = check_win(board)
    assert result is True




def test_check_horizontal_row_1_with_o():
    # Board: positions 1-3 are O
    board = {
        1: "O",
        2: "O",
        3: "O",
        4: "",
        5: "",
        6: "",
        7: "",
        8: "",
        9: ""
    }
    result = check_win(board)
    assert result is True


def test_check_vertical_column_1_with_o():
    # Positions 1,4,7 are O
    board = {
        1: "O",
        2: "",
        3: "",
        4: "O",
        5: "",
        6: "",
        7: "O",
        8: "",
        9: ""
    }
    result = check_win(board)
    assert result is True


def test_check_diagonal_top_left_to_bottom_right_with_o():
    # Positions 1,5,9 are O
    board = {
        1: "O",
        2: "",
        3: "",
        4: "",
        5: "O",
        6: "",
        7: "",
        8: "",
        9: "O"
    }
    result = check_win(board)
    assert result is True


# Mutant tests (assuming mutants change indices in checks that should be correct)


    # If the mutant changes to compare positions 2, it's not a win but original does detect. So this test passes on original and may fail on mutant if index wrong.





# The above tests pass on original code because they correctly evaluate the conditions,
# while mutants that change indices or operators will produce incorrect results.
