import pytest
from unittest.mock import AsyncMock, MagicMock
from bot.exts.fun.tic_tac_toe import TicTacToe

class MockGame:
    def __init__(self, over=True, canceled=False, draw=False, players=None):
        self.over = over
        self.canceled = canceled
        self.draw = draw
        self.players = players or ["Player1", "Player2"]

class MockContext:
    def __init__(self):
        self.send = AsyncMock()
        self.paginator = MagicMock()
        self.embed = MagicMock()
        self.channel = MagicMock()
        self.author = MagicMock()






