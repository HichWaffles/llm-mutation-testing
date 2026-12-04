import pytest
from unittest.mock import AsyncMock, MagicMock
from bot.exts.fun.uwu import setup
from bot.exts.fun.uwu import Uwu  # Assuming Uwu is defined in the same module


@pytest.mark.asyncio
async def test_setup_does_not_raise_exception():
    bot = MagicMock()
    async def dummy_func(*args):
        pass
    bot.add_cog = dummy_func
    await setup(bot)
    # No exception expected as per the code; no actual error path tested
    # The test may not be sufficient but passes if no exceptions are raised
    pass
