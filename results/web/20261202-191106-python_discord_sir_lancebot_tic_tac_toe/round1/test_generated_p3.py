import pytest
from unittest.mock import AsyncMock, MagicMock, Mock
from bot.exts.fun.tic_tac_toe import Player
import discord
from typing import Any, Awaitable, Tuple
import asyncio  # Added missing import


@pytest.mark.asyncio
async def test_get_move_timeout():
    # Setup mock context and message
    ctx = MagicMock()
    msg = MagicMock(id=123)
    user = MagicMock(spec=discord.User)
    user.id = 456
    player = Player(user, ctx, symbol='X')
    
    # Mock the bot's wait_for method to raise a timeout error (TimeoutError)
    async def fake_wait_for(*args, **kwargs):
        await asyncio.sleep(0)  # Simulate no reactions received within time
        raise asyncio.TimeoutError("Timeout")  # Correct exception
    
    ctx.bot.wait_for = fake_wait_for
    
    # Call get_move with empty board (but actual board isn't used here since check depends on msg.id etc.)
    result = await player.get_move({}, None)
    assert isinstance(result, tuple)
    assert result[0] is True
    assert result[1] is None


