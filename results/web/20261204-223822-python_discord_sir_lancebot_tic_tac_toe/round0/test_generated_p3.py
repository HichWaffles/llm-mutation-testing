import pytest
from unittest.mock import AsyncMock, MagicMock, Mock
from bot.exts.fun.tic_tac_toe import Player, Emojis
from discord.message import Message
from discord.user import User


@pytest.mark.asyncio
async def test_get_move_timeout():
    # Arrange
    player = Player(user=MagicMock(id=1), ctx=MagicMock(bot=MagicMock()), symbol='X')
    mock_msg = MagicMock(id=123)
    board = {}
    
    async def wait_for_mock(*args, **kwargs):
        raise TimeoutError
    
    player.ctx.bot.wait_for = AsyncMock(side_effect=wait_for_mock)
    
    # Act
    result, pos = await player.get_move(board, mock_msg)
    
    # Assert
    assert isinstance(result, bool)
    assert result is True
    assert pos is None




