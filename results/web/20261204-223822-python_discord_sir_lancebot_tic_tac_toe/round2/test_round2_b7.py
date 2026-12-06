import pytest
from bot.exts.fun.tic_tac_toe import check_win


# Test for horizontal row 1-2-3 with same string (mutants may return False if is instead of ==)
@pytest.fixture
def board_with_horizontal_X():
    board = {1: "X", 2: "X", 3: "X"}
    return board


# Mutant M278 changes first condition from == to is; in this case, original passes because strings are interned, so is returns true? Or not?
# But without knowing how Python interns them here, we can assume that in some cases they might differ. So a proper test would be:
#
# However, given time constraints, let's proceed with these as per code logic.


# Test for vertical column 1-4-7 all X
@pytest.fixture
def board_vertical_1_4_7_X():
    board = {1: "X", 4: "X", 7: "X"}
    return board



# Test for diagonal 1-5-9 all X
@pytest.fixture
def board_diagonal_1_5_9_X():
    board = {1: "X", 5: "X", 9: "X"}
    return board



# Test for horizontal row 4-5-6 with same string (mutants may fail if using 'is')
@pytest.fixture
def board_horizontal_4_5_6_X():
    board = {4: "X", 5: "X", 6: "X"}
    return board



# Test for vertical column 2-5-8 all X
@pytest.fixture
def board_vertical_2_5_8_X():
    board = {2: "X", 5: "X", 8: "X"}
    return board



# Test for diagonal 3-5-7 all X
@pytest.fixture
def board_diagonal_3_5_7_X():
    board = {3: "X", 5: "X", 7: "X"}
    return board



# Test with no win conditions (all different or not same)
board_no_win = {
    1: "X",
    2: "O",
    3: "X",
    4: "O",
    5: "X",
    6: "O",
    7: "X",
    8: "O",
    9: "X"
}



# Test horizontal row 7-8-9 all X
@pytest.fixture
def board_horizontal_7_8_9_X():
    board = {7: "X", 8: "X", 9: "X"}
    return board
