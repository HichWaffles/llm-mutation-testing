import pytest
from bot.exts.fun.tic_tac_toe import TicTacToe
from unittest.mock import AsyncMock, MagicMock


@pytest.mark.asyncio
async def test_game_does_not_exist():
    # Setup: no games, game_id=1
    mock_ctx = MagicMock()
