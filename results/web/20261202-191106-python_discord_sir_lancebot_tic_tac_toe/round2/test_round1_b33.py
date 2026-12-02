import pytest
from bot.exts.fun.tic_tac_toe import Game
from unittest.mock import MagicMock

# Mocking the Context and other dependencies for testing
@pytest.fixture
def mock_context():
    return MagicMock(bot=MagicMock(), channel=MagicMock())

@pytest.fixture
def game_with_board():
    board = ['X', 'X', 'X', 'O', 'O', 'O', ' ', ' ', ' ']
    game = Game(players=[], ctx=mock_context())
    game.board = board
    return game

