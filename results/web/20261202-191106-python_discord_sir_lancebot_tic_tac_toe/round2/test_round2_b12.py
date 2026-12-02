import pytest
from bot.exts.fun.tic_tac_toe import Player, Emojis
from unittest.mock import AsyncMock, MagicMock, patch
import discord

@pytest.fixture
def mocked_player():
    # Mocked User object for self.user.id
    class MockUser:
        def __init__(self, id):
            self.id = id
    user = MockUser(1)
    
    ctx_mock = MagicMock()
    ctx_mock.bot = MagicMock()
    msg = MagicMock(id=123)
    player = Player(user, ctx_mock, 'X')
    return player, msg


# Test M173: u.id < self.user.id

# Test M174: msg.id < r.message.id

# Test M205: u.id > self.user.id

# Test M223: msg.id >= r.message.id
