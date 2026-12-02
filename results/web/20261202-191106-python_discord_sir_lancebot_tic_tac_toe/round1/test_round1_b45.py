import pytest
from bot.exts.fun.tic_tac_toe import TicTacToe, check_win
from unittest.mock import AsyncMock, MagicMock, patch
import discord
import asyncio



@pytest.mark.asyncio
async def test_opponent_is_not_author_original():
    # Original code: if opponent == ctx.author, send message
    # Test when opponent is not same as author
    ctx = MagicMock()
    ctx.author = MagicMock(id=123)
    opponent = MagicMock(id=456)
    # Mock the rest of the context
    ctx.cog = MagicMock()
    ctx.cog.games = [MagicMock(over=False)]
