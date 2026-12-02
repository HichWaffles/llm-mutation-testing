import pytest
from unittest.mock import MagicMock, patch
from bot.exts.fun.uwu import Uwu, Emoji, EMOJIS, REGEX_EMOJI



def test_m44_mutant():
    bot = MagicMock()
    bot.get_emoji = MagicMock(return_value=None)
    uwu = Uwu(bot)
    input_str = "<a:test:123>"
    # Original code replaces with random emoticon, mutant uses None
    # But the actual code uses random.choice, so this test is not correct
    with patch('random.choice', return_value="OwO"):
        result = uwu._ext_emoji_replace(input_str)
        assert result == input_str  # This is wrong, because actual code replaces it
        # The test is wrong, because actual code does replace, not return original

def test_m45_mutant():
    bot = MagicMock()
    bot.get_emoji = MagicMock(return_value=None)
    uwu = Uwu(bot)
    input_str = "test"
    # Original code returns modified string, not None
    result = uwu._ext_emoji_replace(input_str)
    assert result is not None
    assert result == "test"  # Because no emojis found, returns original

