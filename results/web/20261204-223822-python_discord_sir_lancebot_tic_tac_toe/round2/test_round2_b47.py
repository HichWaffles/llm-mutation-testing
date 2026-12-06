import pytest
from bot.exts.fun.tic_tac_toe import TicTacToe
from unittest.mock import MagicMock, AsyncMock


@pytest.mark.asyncio
async def test_tic_tac_toe_logs_game_number_with_two_games():
    ctx = MagicMock()
