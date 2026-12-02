import pytest
from unittest.mock import AsyncMock, Mock, patch
from bot.exts.fun.tic_tac_toe import Player, Emojis
from discord import User, Message, Reaction

@pytest.fixture
def mock_user():
    return Mock(id=123)

@pytest.fixture
def mock_ctx():
    return Mock(bot=Mock(), wait_for=AsyncMock(return_value=(Mock(reaction=Mock(message=Mock(id=456))), None)))

@pytest.fixture
def mock_message():
    msg = Mock(id=456)
    return msg

@pytest.fixture
def mock_reaction():
    react = Mock(emoji="1️⃣", message=Mock(id=456))
    return react

@pytest.fixture
def player(mock_user, mock_ctx, mock_message, mock_reaction):
    player = Player(user=mock_user, ctx=mock_ctx, symbol="X")
    return player

@pytest.mark.asyncio
async def test_get_move_timeout(player, mock_ctx, mock_message):
    # Mock the board with some values
    board = {1: "X", 2: "O", 3: "X", 4: "O", 5: "X", 6: "O", 7: "X", 8: "O", 9: "X"}
    # Wait for reaction is set to timeout
    mock_ctx.bot.wait_for = AsyncMock(side_effect=TimeoutError)
    result, pos = await player.get_move(board, mock_message)
    assert result is True
    assert pos is None



