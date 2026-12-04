import re
import pytest
from bot.exts.fun.uwu import Uwu
from unittest.mock import MagicMock, AsyncMock, patch
from discord import Message, Embed

class TestUwu:
        # Original code has aliases, mutant removes them, so this test should pass on original, fail on mutant
        # But how to test that? The test is checking the original code's aliases, which are present, so it passes.



    @pytest.mark.asyncio
    async def test_uwu_command_no_text_and_message(self):
        bot = MagicMock()
        uwu = Uwu(bot)
        message = MagicMock()
        message.embeds = [MagicMock()]
        ctx = MagicMock()
        ctx.message = message
        ctx.message.reference = MagicMock()
        ctx.message.reference.resolved = None
        # No text provided, so it tries to get message reference, which is None
        # So it raises an error, but original code has a check for text being None
