import pytest
from bot.exts.fun.tic_tac_toe import is_channel_free
from unittest.mock import AsyncMock, MagicMock



@pytest.mark.asyncio
async def test_is_channel_free_one_game_not_over_same_channel():
    ctx = AsyncMock()
    game = MagicMock()
