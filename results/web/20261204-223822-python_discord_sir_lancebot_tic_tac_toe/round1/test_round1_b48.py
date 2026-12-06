import pytest
from bot.exts.fun.tic_tac_toe import Game, check_win, Player
from unittest.mock import AsyncMock, MagicMock, patch
import discord



@pytest.mark.asyncio
async def test_check_win_vertical_column_original():
    board = {1: 'X', 4: 'X', 7: 'X', 2: 'X', 5: 'X', 8: 'X', 3: 'X', 6: 'X', 9: 'X'}
    assert check_win(board) is True

@pytest.mark.asyncio
async def test_check_win_all_positions_are_X_original():
    board = {1: 'X', 2: 'X', 3: 'X', 4: 'X', 5: 'X', 6: 'X', 7: 'X', 8: 'X', 9: 'X'}
    assert check_win(board) is True

@pytest.mark.asyncio
async def test_check_win_mutant_m418():
    # Mutant M418: doesn't call check_win, so no win is detected
    # Test with a winning board
    board = {1: 'X', 2: 'X', 3: 'X', 4: 'O', 5: 'O', 6: 'O', 7: 'O', 8: 'O', 9: 'O'}
    # Original check_win should return True for the first row (1-3)
    assert check_win(board) is True
