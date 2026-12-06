import pytest
from bot.exts.fun.tic_tac_toe import check_win


def test_check_win_vertical_column_3_mutated_m388():
    # Original: board[3], board[6], board[9] are 'X' -> True
    # Mutant M388 checks board[3], board[7], board[9]
    board = {1: 'O', 2: 'O', 3: 'X',
             4: 'O', 5: 'O', 6: 'X',
             7: 'O', 8: 'O', 9: 'X'}
    expected_original = True
    expected_mutant = False  # Because mutant is checking position 7 which is O here
    
    assert check_win(board) == expected_original


def test_check_win_diagonal_right_corner_mutated_m389():
    # Original condition for diagonal (board[3]==board[5]==board[9]) would be X,X,X?
    # Let's say positions 3= 'X', 5='X', 9='X'
    board = {1: 'O', 2: 'O', 3: 'X',
             4: 'O', 5: 'X', 6: 'O',
             7: 'O', 8: 'O', 9: 'X'}
    
    # In original code, this line is part of the diagonals. So it should return true.
    # Mutant M389 changes that to board[3] == board[5] == board[9], but in reality, what does it do? Wait,
    # The actual mutation was changing "board[3] == board[6] == board[9]" into "board[3] == board[5] == board[9]"
    # But how does that affect a scenario where 3,5,9 are same?

    # For example, if those three are all X:
    assert check_win(board) == True


def test_check_win_diagonal_left_corner_mutated_m390():
    # Original condition for diagonal (board[3] == board[6] == board[9]) may be affected
    # Let's say positions 3= 'X', 6='X', 9='X'
    board = {1: 'O', 2: 'O', 3: 'X',
             4: 'O', 5: 'O', 6: 'X',
             7: 'O', 8: 'O', 9: 'X'}
    
    expected_original = True  # because original checks vertical column 3
    expected_mutant = False  # mutant is checking position 8 instead of 9?
