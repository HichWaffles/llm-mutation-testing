import re
import pytest
from bot.exts.fun.uwu import setup, Uwu
from unittest.mock import MagicMock, AsyncMock


@pytest.mark.asyncio
async def test_uwu_init_sets_bot():
    bot = MagicMock()
    cog = Uwu(bot)
    assert cog.bot is bot


