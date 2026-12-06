import pytest
from bot.exts.fun.tic_tac_toe import AI, check_win
import discord
import random
import asyncio
from unittest.mock import AsyncMock

# Mocking the board for testing
def create_board(positions):
    board = {}
    for i, val in positions.items():
        board[i] = val
    return board

# Test for empty board with original code

# Test for empty board with mutant M550 (no symbols loop)

# Test for empty board with mutant M551 (no moves loop)

# Test for board with center filled

# Test for board with center not filled

# Test for board with corner filled
