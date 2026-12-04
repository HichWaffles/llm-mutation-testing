import re
import pytest
from bot.exts.fun.uwu import Uwu
from unittest.mock import MagicMock


@pytest.mark.asyncio
async def test_can_display_returns_false_when_get_emoji_returns_none():
    bot = MagicMock()
    # Mock get_emoji to return None for the original UID
    # Assume UID is 123 for this test
    emoji = MagicMock(uid=123)
    bot.get_emoji.side_effect = lambda x: None if x == 123 else MagicMock()
