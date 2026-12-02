import pytest
from bot.exts.fun.tic_tac_toe import Game
from unittest.mock import AsyncMock, MagicMock, patch
import discord
from discord import Message, Reaction, User, Emoji

# Mocking the Context and other objects
class MockContext:
    def __init__(self):
        self.bot = MagicMock()
        self.message = MagicMock(id=123)
        self.channel = MagicMock()
        self.author = MagicMock()
        self.user = MagicMock()
        self.send = AsyncMock(return_value=MagicMock(id=123))
        self.bot.wait_for = AsyncMock()

# Mock Player class for testing
class Player:
    def __init__(self, user):
        self.user = user

    def __str__(self):
        return self.user.mention

# Mock User for testing
class MockUser:
    def __init__(self, mention):
        self.mention = mention

# Mock Emojis
Emojis = type('Emojis', (object,), {
    'confirmation': '✅',
    'decline': '❌'
})

# Mock CONFIRMATION_MESSAGE
CONFIRMATION_MESSAGE = "test message"

# Setup the Game with mock players and context
@pytest.fixture
def game():
    players = [Player(MockUser("Requester")), Player(MockUser("Opponent"))]
    ctx = MockContext()
    game_instance = Game(players, ctx)
    return game_instance








