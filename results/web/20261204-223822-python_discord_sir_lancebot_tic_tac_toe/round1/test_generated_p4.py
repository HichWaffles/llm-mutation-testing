import discord
import pytest
from unittest.mock import MagicMock
from bot.exts.fun.tic_tac_toe import Player

@pytest.mark.asyncio
async def test_player_str_returns_user_mention():
    # Arrange
    user = MagicMock(spec=discord.User)
    user.mention = "@test_user"
    ctx = MagicMock(spec=discord.ext.commands.Context)
    symbol = "X"
    player = Player(user, ctx, symbol)
    
    # Act
    result = str(player)
    
    # Assert
    assert result == "@test_user"
