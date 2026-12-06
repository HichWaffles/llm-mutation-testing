import pytest
from unittest.mock import MagicMock
from bot.exts.fun.tic_tac_toe import Game

@pytest.fixture
def game():
    mock_ctx = MagicMock()
    return Game(players=[], ctx=mock_ctx)


