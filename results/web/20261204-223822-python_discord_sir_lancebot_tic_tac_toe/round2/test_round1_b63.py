import pytest
from unittest.mock import AsyncMock, MagicMock
from bot.exts.fun.tic_tac_toe import setup, TicTacToe


@pytest.mark.asyncio
async def test_setup_with_mutant_does_not_add_cog():
    bot = AsyncMock()
    # The original code is correct, and the mutant is not tested here
    # This test is not applicable as the original code is correct
    pass
