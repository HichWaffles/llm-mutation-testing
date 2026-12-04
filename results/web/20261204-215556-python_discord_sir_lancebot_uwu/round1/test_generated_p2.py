import pytest
from bot.exts.fun.uwu import Emoji
from unittest.mock import MagicMock

def test_can_display_returns_true_when_get_emoji_returns_non_none():
    bot = MagicMock()
    bot.get_emoji = MagicMock(return_value=MagicMock())
    # Assuming 'name' is a required parameter, but it's not used in can_display
    emoji = Emoji(name='test', uid=123)
    result = emoji.can_display(bot)
    assert result is True

def test_can_display_returns_false_when_get_emoji_returns_none():
    bot = MagicMock()
    bot.get_emoji = MagicMock(return_value=None)
    emoji = Emoji(name='test', uid=123)
    result = emoji.can_display(bot)
    assert result is False

def test_can_display_returns_true_when_get_emoji_returns_valid_emoji():
    bot = MagicMock()
    bot.get_emoji = MagicMock(return_value=MagicMock())
    emoji = Emoji(name='test', uid=456)
    result = emoji.can_display(bot)
    assert result is True

def test_can_display_returns_false_when_get_emoji_returns_none_for_different_uid():
    bot = MagicMock()
    bot.get_emoji = MagicMock(return_value=None)
    emoji = Emoji(name='test', uid=789)
    result = emoji.can_display(bot)
    assert result is False

def test_can_display_returns_true_for_existing_emoji_in_server():
    bot = MagicMock()
    bot.get_emoji = MagicMock(return_value=MagicMock())
    emoji = Emoji(name='test', uid=100)
    result = emoji.can_display(bot)
    assert result is True

def test_can_display_returns_false_for_non_existent_emoji():
    bot = MagicMock()
    bot.get_emoji = MagicMock(return_value=None)
    emoji = Emoji(name='test', uid=200)
    result = emoji.can_display(bot)
    assert result is False
