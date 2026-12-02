import pytest
import re
from unittest.mock import AsyncMock, MagicMock, patch
from bot.exts.fun.uwu import Uwu, REGEX_PUNCTUATION

@pytest.fixture
def bot():
    return MagicMock()

@pytest.fixture
def uwu(bot):
    return Uwu(bot=bot)

def test_emoji_method_calls_regex_substitution(uwu):
    # Test that _emoji uses the REGEX_PUNCTUATION
    with patch.object(uwu, '_emoji_replace', return_value="replaced"):
        result = uwu._emoji(strength=1, input_string="!")
        assert result == "replaced"
        # Check that the regex is applied with the correct parameters
        # Since the replacement is done via re.sub, it's hard to mock without knowing the actual replacement logic

def test_emoji_method_with_no_punctuation(uwu):
    result = uwu._emoji(strength=1, input_string="abc")
    assert result == "abc"

def test_emoji_method_with_period(uwu):
    with patch.object(uwu, '_emoji_replace', return_value=":D"):
        result = uwu._emoji(strength=1, input_string=".")
        assert result == ":D"

def test_emoji_method_with_question_mark(uwu):
    with patch.object(uwu, '_emoji_replace', return_value=":?)"):
        result = uwu._emoji(strength=1, input_string="?")
        assert result == ":?)"

def test_emoji_method_with_exclamation_mark(uwu):
    with patch.object(uwu, '_emoji_replace', return_value=":o"):
        result = uwu._emoji(strength=1, input_string="!")
        assert result == ":o"

def test_emoji_method_with_newline(uwu):
    with patch.object(uwu, '_emoji_replace', return_value="\\n"):
        result = uwu._emoji(strength=1, input_string="\n")
        assert result == "\\n"

def test_emoji_method_with_tab(uwu):
    with patch.object(uwu, '_emoji_replace', return_value="\\t"):
        result = uwu._emoji(strength=1, input_string="\t")
        assert result == "\\t"




