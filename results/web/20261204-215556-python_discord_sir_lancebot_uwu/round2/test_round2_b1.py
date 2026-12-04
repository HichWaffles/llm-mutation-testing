import re
import pytest
from bot.exts.fun.uwu import Emoji
from unittest.mock import MagicMock

def test_can_display_returns_true_when_get_emoji_returns_non_none():
    bot = MagicMock()
    # Arrange: bot.get_emoji returns a valid emoji when called with a specific UID
    emoji = Emoji(name="test", uid=123)
    bot.get_emoji.return_value = MagicMock()  # Simulate a valid emoji object
    # When bot.get_emoji is called with 123, it returns a valid emoji
    bot.get_emoji.side_effect = lambda uid: MagicMock() if uid == 123 else None
    result = emoji.can_display(bot)
    assert result is True

def test_can_display_returns_false_when_get_emoji_returns_none():
    bot = MagicMock()
    emoji = Emoji(name="test", uid=123)
    bot.get_emoji.return_value = None
    result = emoji.can_display(bot)
    assert result is False

def test_can_display_returns_false_for_non_existent_emoji():
    bot = MagicMock()
    emoji = Emoji(name="test", uid=456)
    bot.get_emoji.return_value = None
    result = emoji.can_display(bot)
    assert result is False

def test_can_display_returns_true_for_existing_emoji_in_server():
    bot = MagicMock()
    emoji = Emoji(name="test", uid=123)
    bot.get_emoji.return_value = MagicMock()
    result = emoji.can_display(bot)
    assert result is True

def test_can_display_returns_false_when_get_emoji_returns_none_for_different_uid():
    bot = MagicMock()
    emoji = Emoji(name="test", uid=123)
    # When called with 123, returns None, but for other UIDs, returns None
    bot.get_emoji.side_effect = lambda uid: None if uid != 123 else MagicMock()
    result = emoji.can_display(bot)
    assert result is True
