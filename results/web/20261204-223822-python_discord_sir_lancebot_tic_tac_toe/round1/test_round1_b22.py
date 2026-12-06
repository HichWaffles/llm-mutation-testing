import pytest
from bot.exts.fun.tic_tac_toe import Player
from unittest.mock import AsyncMock, MagicMock, patch
import discord
import asyncio




@pytest.mark.asyncio
async def test_get_move_with_timeout():
    ctx = MagicMock()
    msg = MagicMock(id=123)
    user = MagicMock(id=456)
    player = Player(user, ctx, 'X')
    
    # Mock the wait_for to raise TimeoutError
    ctx.bot.wait_for = AsyncMock(side_effect=asyncio.TimeoutError)
    
    result = await player.get_move({}, msg)
    assert result[0] is True
    assert result[1] is None

