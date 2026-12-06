import pytest
from bot.exts.fun.tic_tac_toe import Game
from unittest.mock import AsyncMock, Mock
import discord
from bot.exts.fun.tic_tac_toe import Emojis, CONFIRMATION_MESSAGE

@pytest.mark.asyncio
async def test_get_confirmation_timeout():
    # Setup mock context
    mock_ctx = AsyncMock()
    mock_ctx.bot = AsyncMock()
    mock_ctx.send = AsyncMock(return_value=AsyncMock(id=123))
    mock_ctx.message = Mock()
    mock_ctx.message.id = 123
    mock_players = [Mock(user=Mock(mention="Player1")), Mock(user=Mock(mention="Player2"))]
    game = Game(players=mock_players, ctx=mock_ctx)
    
    # Mock wait_for to raise TimeoutError
    mock_ctx.bot.wait_for = AsyncMock(side_effect=TimeoutError)
    
    # Call get_confirmation
    result = await game.get_confirmation()
    
    # Assert the result
    assert result == (False, "Running out of time... Cancelled game.")


