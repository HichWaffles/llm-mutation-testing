import pytest
from bot.exts.fun.tic_tac_toe import TicTacToe
from unittest.mock import AsyncMock, MagicMock

class MockGame:
    def __init__(self, over, canceled, draw, winner, loser, players):
        self.over = over
        self.canceled = canceled
        self.draw = draw
        self.winner = winner
        self.loser = loser
        self.players = players

class MockContext:
    def __init__(self):
        self.send = AsyncMock()
        self.embed = MagicMock()
        self.paginator = MagicMock()


    # The LinePaginator.paginate is called with these games
    # Since the exact pagination is not tested, we assume it's handled correctly

    # Again, assuming pagination is handled, the message is generated correctly
