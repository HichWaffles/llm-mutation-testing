import pytest
from bot.exts.fun.tic_tac_toe import Game, check_win, Player
from unittest.mock import AsyncMock, Mock, MagicMock
import discord
import asyncio

# Mocking the Context and Message classes for testing
class MockContext:
    def __init__(self):
        self.bot = Mock()
        self.send = AsyncMock()
        self.message = Mock()
        self.message.id = 123
        self.message.reactions = []
        self.message.clear_reaction = Mock()
        self.message.edit = Mock()
        self.message.clear_reactions = Mock()

class MockPlayer:
    def __init__(self, user, ctx, symbol):
        self.user = user
        self.ctx = ctx
        self.symbol = symbol

    async def get_move(self, board, msg):
        # Mocked get_move to return timeout and pos
        return (False, 1)

class MockAI:
    def __init__(self, user, ctx, symbol):
        self.user = user
        self.ctx = ctx
        self.symbol = symbol

    async def get_move(self, board, msg):
        # Mocked AI move
        return (False, 1)

# Test for message sent during player's turn

# Test for message sent when it's player's turn

# Test for message when timeout occurs

# Test for board update after move

# Test for win check after move

# Test for draw after all moves

# Test for game over after win
