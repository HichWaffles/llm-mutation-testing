import pytest
from unittest.mock import MagicMock

from bot.exts.fun.uwu import Emoji


def test_can_display_returns_true_when_emoji_exists():
    bot = MagicMock()
    bot.get_emoji.return_value = MagicMock()  # Any non-None value
    emoji = Emoji(uid=123, name="test")
    result = emoji.can_display(bot)
    assert result is True


def test_can_display_returns_false_when_emoji_does_not_exist():
    bot = MagicMock()
    bot.get_emoji.return_value = None
    emoji = Emoji(uid=456, name="test")
    result = emoji.can_display(bot)
    assert result is False


def test_can_display_with_uid_1_and_emoji_exists():
    bot = MagicMock()
    bot.get_emoji.return_value = MagicMock()
    emoji = Emoji(uid=1, name="test")
    result = emoji.can_display(bot)
    assert result is True


def test_can_display_with_uid_1_and_emoji_does_not_exist():
    bot = MagicMock()
    bot.get_emoji.return_value = None
    emoji = Emoji(uid=1, name="test")
    result = emoji.can_display(bot)
    assert result is False


def test_can_display_with_uid_2_and_emoji_exists():
    bot = MagicMock()
    bot.get_emoji.return_value = MagicMock()
    emoji = Emoji(uid=2, name="test")
    result = emoji.can_display(bot)
    assert result is True


def test_can_display_with_uid_2_and_emoji_does_not_exist():
    bot = MagicMock()
    bot.get_emoji.return_value = None
    emoji = Emoji(uid=2, name="test")
    result = emoji.can_display(bot)
    assert result is False


def test_can_display_with_uid_3_and_emoji_exists():
    bot = MagicMock()
    bot.get_emoji.return_value = MagicMock()
    emoji = Emoji(uid=3, name="test")
    result = emoji.can_display(bot)
    assert result is True


def test_can_display_with_uid_3_and_emoji_does_not_exist():
    bot = MagicMock()
    bot.get_emoji.return_value = None
    emoji = Emoji(uid=3, name="test")
    result = emoji.can_display(bot)
    assert result is False
