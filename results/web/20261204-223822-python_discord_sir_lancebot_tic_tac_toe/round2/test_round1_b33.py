import pytest
from bot.exts.fun.tic_tac_toe import Game
from unittest.mock import AsyncMock, Mock, patch
import discord
from discord import Message, Reaction, User, Emoji

# Mocking the Context and other objects
class MockContext:
    def __init__(self):
        self.bot = Mock()
        self.message = Mock(id=123)
        self.user = Mock()
        self.players = [Mock(user=Mock()), Mock(user=Mock())]
        self.ctx = self

    async def send(self, content):
        return Mock(id=123, add_reaction=Mock())

    async def bot(self):
        return self.bot

# Helper to create a Game instance with mock context
def create_game():
    ctx = MockContext()
    game = Game(players=ctx.players, ctx=ctx)
    return game

# Test for M106: message.id == confirm_message.id or user == self.players[1].user

# Test for M107: emoji in allowed or message.id is correct

# Test for M108: emoji not in allowed

# Test for M109: message.id != confirm_message.id

# Test for M110: message.id not equal

# Test for M111: user is player 2

# Test for M112: skips wait_for, returns None
