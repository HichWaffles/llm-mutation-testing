import re
import pytest
from bot.exts.fun.uwu import Uwu
from unittest.mock import MagicMock, AsyncMock, patch
from discord import Message, Embed  # Removed Embeds as it's not present

class TestUwuCommand:
    @pytest.fixture
    def bot(self):
        return MagicMock()

    @pytest.fixture
    def uwu_instance(self, bot):
        return Uwu(bot=bot)

        # Original code: text is None, so it uses reference.resolved
        # Then, since text is not None (resolved is "test"), it proceeds
        # But the code then checks if text is None, which is not the case
        # So it should not raise an error
        # This test is to check that when text is None but reference is not None, it proceeds


        # Original code: text is a Message, so it gets embeds and content
        # So it should process the message's content and embeds

        # Original code: text is a Message, but no embeds, so it proceeds to get text and embed

        # Original code: text is not None, so it proceeds to clean content and process

        # Original code: if embeds is present, it processes the first embed

        # Original code: no embeds, so it processes text and embed

        # Original code: text is present, so it proceeds to clean and process

        # Original code: if embed is present, it processes it

        # Original code: text is None, so it raises error

        # Original code: text is None, so it uses resolved, then proceeds
        # No error is raised, but text is now "test"

        # Original code: text is None, and resolved is None, so it raises error

    @pytest.mark.asyncio
    async def test_uwu_command_text_is_message_with_embeds(self, uwu_instance, bot):
        ctx = MagicMock()
        ctx.message = MagicMock()
        ctx.message.reference = MagicMock()
        ctx.message.reference.resolved = None
        text = MagicMock()
        text.__class__ = Message
        text.embeds = [MagicMock()]
