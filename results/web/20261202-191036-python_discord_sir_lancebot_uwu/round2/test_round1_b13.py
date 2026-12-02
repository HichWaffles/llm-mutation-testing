import pytest
from unittest.mock import MagicMock, patch
from bot.exts.fun.uwu import Uwu, Emoji, EMOJIS, REGEX_EMOJI


def test_uwuify_emoji_can_display():
    bot = MagicMock()
    bot.get_emoji = MagicMock(return_value="mock_emoji")
    uwu = Uwu(bot)
    input_str = "<a>:emoji:123>"
    result = uwu._ext_emoji_replace(input_str)
    assert result == input_str

def test_uwuify_no_emoji_found():
    bot = MagicMock()
    bot.get_emoji = MagicMock(return_value=None)
    uwu = Uwu(bot)
    input_str = "no_emoji_here"
    result = uwu._ext_emoji_replace(input_str)
    assert result == input_str


def test_uwuify_with_emoji_that_can_be_displayed():
    bot = MagicMock()
    bot.get_emoji = MagicMock(return_value="mock_emoji")
    uwu = Uwu(bot)
