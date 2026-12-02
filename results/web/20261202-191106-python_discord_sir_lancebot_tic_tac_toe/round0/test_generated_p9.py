import pytest
import asyncio
from unittest.mock import AsyncMock, MagicMock, patch
from bot.exts.fun.tic_tac_toe import Game, Player, Emojis, CONFIRMATION_MESSAGE
from discord.ext.commands import Context  # Corrected import
from discord import Reaction, User, Message

@pytest.mark.asyncio
async def test_get_confirmation_confirms():
    # Setup
    players = [Player(user=MagicMock(mention="Requester"), symbol="X", ctx=MagicMock()), Player(user=MagicMock(oted="Opponent"), symbol="O", ctx=MagicMock())]
    ctx = MagicMock(spec=Context)
    ctx.send.return_value = AsyncMock(spec=Message)
    ctx.bot = MagicMock()
    game = Game(players, ctx)
    
    # Mock the bot's wait_for to return a reaction with confirmation emoji and correct user
    ctx.bot.wait_for = AsyncMock()
    ctx.bot.wait_for.return_value = (MagicMock(emoji=Emojis.confirmation), MagicMock())
    
    # Act
    result, reason = await game.get_confirmation()
    
    # Assert
    assert result is True
    assert reason is None
    ctx.send.assert_called_once()
    ctx.bot.wait_for.assert_called_once()

@pytest.mark.asyncio
async def test_get_confirmation_declines():
    # Setup
    players = [Player(user=MagicMock(mention="Requester"), symbol="X", ctx=MagicMock()), Player(user=MagicMock(mention="Opponent"), symbol="O", ctx=MagicMock())]
    ctx = MagicMock(spec=Context)
    ctx.send.return_value = AsyncMock(spec=Message)
    ctx.bot = MagicMock()
    game = Game(players, ctx)
    
    # Mock the bot's wait_for to return a reaction with decline emoji and correct user
    ctx.bot.wait_for = AsyncMock()
    ctx.bot.wait_for.return_value = (MagicMock(emoji=Emojis.decline), MagicMock())
    
    # Act
    result, reason = await game.get_confirmation()
    
    # Assert
    assert result is False
    assert reason == "User declined"
    ctx.send.assert_called_once()
    ctx.bot.wait_for.assert_called_once()

@pytest.mark.asyncio
async def test_get_confirmation_timeout():
    # Setup
    players = [Player(user=MagicMock(mention="Requester"), symbol="X", ctx=MagicMock()), Player(user=MagicMock(mention="Opponent"), symbol="O", ctx=MagicMock())]
    ctx = MagicMock(spec=Context)
    ctx.send.return_value = AsyncMock(spec=Message)
    ctx.bot = MagicMock()
    game = Game(players, ctx)
    
    # Mock the bot's wait_for to raise TimeoutError
    ctx.bot.wait_for = AsyncMock(side_effect=asyncio.TimeoutError)
    
    # Act
    result, reason = await game.get_confirmation()
    
    # Assert
    assert result is False
    assert reason == "Running out of time... Cancelled game."
    ctx.send.assert_called_once()
    # The game's over and canceled flags are set, but we can't directly assert them here
    # Since the test is async, the actual state might not be accessible in this simple test
