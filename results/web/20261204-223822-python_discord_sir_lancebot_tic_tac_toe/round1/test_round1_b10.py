import pytest
from bot.exts.fun.tic_tac_toe import check_win







def test_check_win_diagonal_1_5_9():
    board = {1: 'X', 5: 'X', 9: 'X'}
    # The code checks for board[1], board[5], board[9], which are present
    # The other checks (like board[2]) are not in the board, but the code is written to check all lines
