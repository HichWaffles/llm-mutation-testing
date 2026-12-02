import pytest
from bot.exts.fun.tic_tac_toe import AI, check_win
from discord import Member, Message
import random
import copy

# Mocking the board and message for testing
def create_board(positions):
    board = {}
    for i, val in enumerate(positions, 1):
        board[i] = val
    return board

# Test for AI.get_move with an empty board

# Test for AI.get_move with a board where possible_moves is [5]

# Test for AI.get_move with a board where open_corners is not empty

# Test for AI.get_move with a board where open_corners is empty and 5 is present

# Test for AI.get_move with a board where open_edges are present
