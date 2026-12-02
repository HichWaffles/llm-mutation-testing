import pytest
from unittest.mock import AsyncMock, MagicMock, patch
from bot.exts.fun.tic_tac_toe import TicTacToe
from bot.exts.fun.tic_tac_toe import LinePaginator

# Mock for LinePaginator.paginate
class MockPaginator:
    def __init__(self):
        self.called = False
        self.args = None
        self.kwargs = None

    def paginate(self, *args, **kwargs):
        self.called = True
        self.args = args
        self.kwargs = kwargs

# Mock for Context
class MockContext:
    def send(self, content):
        self.sent_content = content
        self.sent_embed = None
    def embeds(self):
        return []
    def paginator(self):
        return MockPaginator()

# Test for M440: draw game shows wrong player

# Test for M441: game number is i+2
