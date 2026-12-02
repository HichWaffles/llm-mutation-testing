import pytest
from unittest.mock import AsyncMock, MagicMock
from bot.exts.fun.tic_tac_toe import is_channel_free








@pytest.mark.asyncio
async def test_is_channel_free_mutant_m126():
    # Mutant M126 checks games that are over
    ctx = AsyncMock()
    game = MagicMock()
    game.channel = "channel1"
    game.over = True
    ctx.cog.games = [game]
