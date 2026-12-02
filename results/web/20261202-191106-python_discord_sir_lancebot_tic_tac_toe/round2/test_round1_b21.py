import pytest
from bot.exts.fun.tic_tac_toe import AI, check_win
import random
import asyncio

# Mocking Emojis for testing purposes
class Emojis:
    o_square = 'o'
    x_square = 'x'
    number_emojis = {1: '1', 2: '2', 3: '3', 4: '4', 5: '5', 6: '6', 7: '7', 8: '8', 9: '9'}

# Helper to create a board with specific positions
def create_board(positions):
    board = {}
    for pos in positions:
        board[pos] = Emojis.number_emojis[pos]
    return board

# Test for empty board with original code
@pytest.mark.asyncio
async def test_get_move_empty_board_original():
    board = {}
