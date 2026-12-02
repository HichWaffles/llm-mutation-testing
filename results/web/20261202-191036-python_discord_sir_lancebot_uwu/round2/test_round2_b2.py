import pytest
from unittest.mock import MagicMock

@pytest.mark.asyncio
async def test_can_display_returns_true_when_emoji_exists():
    # Arrange: Bot has an emoji with UID 1
    bot = MagicMock()
    bot.get_emoji = MagicMock(return_value=MagicMock(uid=1))
    emoji = MagicMock(uid=1)
    
    # Act
    result = emoji.can_display(bot)
