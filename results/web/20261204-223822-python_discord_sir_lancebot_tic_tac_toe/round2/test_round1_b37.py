import pytest
from bot.exts.fun.tic_tac_toe import Game
from unittest.mock import AsyncMock, MagicMock, patch
import discord
from discord import Message, Reaction, User, Emoji

# Mocking the necessary classes and constants
class MockUser:
    def __init__(self, id):
        self.id = id

class MockContext:
    def __init__(self):
        self.bot = MagicMock()
        self.channel = MagicMock()
        self.message = MagicMock()
        self.send = AsyncMock(return_value=MagicMock(id=123))
        self.bot.wait_for = AsyncMock(return_value=(MagicMock(emoji=Emojis.confirmation), None))
        self.bot.get_user = MagicMock(return_value=MockUser(id=1))
        self.bot.get_user = MagicMock(return_value=MockUser(id=2))

class MockPlayer:
    def __init__(self, user, symbol):
        self.user = user
        self.symbol = symbol

class MockEmojis:
    confirmation = "✅"
    decline = "❌"

Emojis = MockEmojis()

CONFIRMATION_MESSAGE = (
    "{opponent}, {requester} wants to play Tic-Tac-Toe against you."
    f"\nReact to this message with {Emojis.confirmation} to accept or with {Emojis.decline} to decline."
)

@pytest.fixture
def mock_game():
    players = [MockPlayer(MockUser(id=1), "X"), MockPlayer(MockUser(id=2), "O")]
    ctx = MockContext()
    game = Game(players, ctx)
    return game






