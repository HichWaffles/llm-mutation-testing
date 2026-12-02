import pytest
from bot.exts.fun.tic_tac_toe import AI, check_win
from discord import Member, Message
import random
import asyncio
import sys

# Mock Emojis module
sys.modules['Emojis'] = type('Emojis', (object,), {
    'number_emojis': {'1': '1', '2': '2', '3': '3', '4': '4', '5': '5', '6': '6', '7': '7', '8': '8', '9': '9'},
    'o_square': 'o',
    'x_square': 'x'
})

# Mocking the board for testing
def create_board(positions):
    board = {}
    for i, emoji in enumerate(positions, 1):
        board[i] = emoji
    return board

# Test for mutant M394: open_corners includes 8 instead of 9

# Test for mutant M395: len(open_corners) > -1 is always true

# Test for mutant M396: if 4 is in possible_moves, return 4

# Test for mutant M397: returns 4 instead of 5
