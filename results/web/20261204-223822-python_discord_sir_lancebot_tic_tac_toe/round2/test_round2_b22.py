import pytest
from bot.exts.fun.tic_tac_toe import Game
from unittest.mock import AsyncMock, Mock, patch
import discord
from discord import Message, Reaction, User, Emoji

# Mocking the necessary classes and functions
class MockContext:
    def __init__(self):
        self.bot = Mock()
        self.channel = Mock()
        self.message = Mock()
        self.user = Mock()
        self.guild = Mock()
        self.send = AsyncMock(return_value=Mock())
        self.bot.wait_for = AsyncMock(return_value=Mock())
        self.bot.get_channel = Mock(return_value=Mock())

class MockPlayer:
    def __init__(self):
        self.user = Mock()
        self.user.mention = "mention"

class MockEmojis:
    confirmation = "✅"
    decline = "❌"

CONFIRMATION_MESSAGE = (
    "{opponent}, {requester} wants to play Tic-Tac-Toe against you."
    f"\nReact to this message with {MockEmojis.confirmation} to accept or with {MockEmojis.decline} to decline."
)

@pytest.fixture
def mock_game():
    players = [MockPlayer(), MockPlayer()]
    ctx = MockContext()
    game = Game(players, ctx)
    return game











