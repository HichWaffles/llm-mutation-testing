import pytest
from unittest.mock import MagicMock

class Emoji:
    def __init__(self, uid, bot):
        self.uid = uid
        self.bot = bot

    def can_display(self, bot: MagicMock) -> bool:
        """Determines if a bot is in a server with the emoji."""
        return bot.get_emoji(self.uid) is not None

def test_can_display_returns_true_when_emoji_exists():
    bot = MagicMock()
    bot.get_emoji.return_value = MagicMock()  # Simulate an emoji exists
    emoji = Emoji(uid=1, bot=bot)
    assert emoji.can_display(bot) == True

def test_can_display_returns_false_when_emoji_does_not_exist():
    bot = MagicMock()
    bot.get_emoji.return_value = None
    emoji = Emoji(uid=1, bot=bot)
    assert emoji.can_display(bot) == False

def test_can_display_with_uid_1_and_emoji_exists():
    bot = MagicMock()
    bot.get_emoji.return_value = MagicMock()
    emoji = Emoji(uid=1, bot=bot)
    assert emoji.can_display(bot) == True

def test_can_display_with_uid_1_and_emoji_does_not_exist():
    bot = MagicMock()
    bot.get_emoji.return_value = None
    emoji = Emoji(uid=1, bot=bot)
    assert emoji.can_display(bot) == False

def test_can_display_with_uid_2_and_emoji_exists():
    bot = MagicMock()
    bot.get_emoji.return_value = MagicMock()
    emoji = Emoji(uid=2, bot=bot)
    assert emoji.can_display(bot) == True

def test_can_display_with_uid_2_and_emoji_does_not_exist():
    bot = MagicMock()
    bot.get_emoji.return_value = None
    emoji = Emoji(uid=2, bot=bot)
    assert emoji.can_display(bot) == False

def test_can_display_with_uid_3_and_emoji_exists():
    bot = MagicMock()
    bot.get_emoji.return_value = MagicMock()
    emoji = Emoji(uid=3, bot=bot)
    assert emoji.can_display(bot) == True

def test_can_display_with_uid_3_and_emoji_does_not_exist():
    bot = MagicMock()
    bot.get_emoji.return_value = None
    emoji = Emoji(uid=3, bot=bot)
    assert emoji.can_display(bot) == False
