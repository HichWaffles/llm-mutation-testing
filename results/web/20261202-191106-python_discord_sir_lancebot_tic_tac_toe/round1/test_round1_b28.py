import pytest
from unittest.mock import AsyncMock, Mock, patch
from bot.exts.fun.tic_tac_toe import Game, Emojis, CONFIRMATION_MESSAGE
from discord import User, Message, Reaction





@pytest.mark.asyncio
async def test_get_confirmation_user_greater_original_code():
    # Mock context and other objects
    ctx = Mock()
    ctx.bot = Mock()
    ctx.send = AsyncMock(returnity=Mock(id=123))
