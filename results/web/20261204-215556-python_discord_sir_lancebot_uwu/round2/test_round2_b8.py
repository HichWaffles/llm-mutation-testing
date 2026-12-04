import re
import pytest
from bot.exts.fun.uwu import Uwu
from unittest.mock import MagicMock, patch, Mock
from typing import Optional, List, Tuple

# Test for normal case where emoji can be displayed
def test_normal_case_emoji_can_be_displayed():
    bot = MagicMock()
    bot.get_emoji = MagicMock(return_value=MagicMock())
    emoji = MagicMock(uid=123, name="test", animated=False)
    emoji.can_display = MagicMock(return_value=True)
    uwu = Uwu(bot)
    input_string = "<:test:123>"
    result = uwu._ext_emoji_replace(input_string)
    # Original code would not replace since can_display is True
    assert result == input_string

# Test for normal case where emoji cannot be displayed

# Test for input string with no emojis
def test_no_emoji_in_input():
    bot = MagicMock()
    bot.get_emoji = MagicMock(return_value=None)
    uwu = Uwu(bot)
    input_string = "Hello, world!"
    result = uwu._ext_emoji_replace(input_string)
    assert result == input_string

# Test for input string with multiple emojis

# Test for input string with animated emoji

# Test for input string with emoji that can be displayed but is not in the bot's server

# Test for input string with emoji that can be displayed but is not in server
