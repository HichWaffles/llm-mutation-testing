import pytest
from unittest.mock import AsyncMock, Mock, patch
from bot.exts.fun.tic_tac_toe import Game, Emojis, CONFIRMATION_MESSAGE
from discord import Message, Reaction, User, Client

@pytest.fixture
def mock_game():
    players = [Mock(spec=Player), Mock(spec=Player)]
    ctx = Mock(spec=object)
    ctx.bot = Mock(spec=Client)
    ctx.send = AsyncMock(return_value=Mock(spec=Message))
    ctx.channel = Mock()
    ctx.message = Mock()
    ctx.message.id = "msg123"
    ctx.bot.wait_for = AsyncMock()
    game = Game(players, ctx)
    game.confirm_message = Mock(spec=Message)
    game.confirm_message.id = "msg123"
    game.over = False
    game.canceled = False
    return game







