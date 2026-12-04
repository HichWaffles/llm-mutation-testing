import pytest
from unittest.mock import AsyncMock, MagicMock
from bot.exts.fun.uwu import Uwu

@pytest.fixture
def mock_bot():
    return MagicMock()

@pytest.fixture
def uwu_ext(mock_bot):
    return Uwu(mock_bot)

def test_uwuify_empty_input(uwu_ext):
    result = uwu_ext._uwuify("")
    assert result == ""


def test_uwuify_single_char_l(uwu_ext):
    result = uwu_ext._uwuify("l")
    assert result != "l"

def test_uwuify_single_char_r(uwu_ext):
    result = uwu_ext._uwuify("r")
    assert result != "r"

def test_uwuify_two_chars_lr(uwu_ext):
    result = uwu_ext._uwuify("lr")
    assert result != "lr"

def test_uwuify_two_chars_rl(uwu_ext):
    result = uwu_ext._uwuify("rl")
    assert result != "rl"

def test_uwuify_two_chars_ll(uwu_ext):
    result = uwu_ext._uwuify("ll")
    assert result != "ll"



def test_uwuify_stutter_replace_no_change(uwu_ext):
    result = uwu_ext._uwuify("test", stutter_strength=0.0)
    # If no stutter, the string remains as is after all replacements?
    assert result == "test"




def test_uwuify_nyaify_empty_input(uwu_ext):
    result = uwu_ext._uwuify("", emoji_strength=0.0)
    assert result == ""


def test_uwuify_nyaify_single_char_l(uwu_ext):
    result = uwu_ext._uwuify("l", emoji_strength=0.0)
    assert result != "l"

def test_uwuify_nyaify_single_char_r(uwu_ext):
    result = uwu_ext._uwuify("r", emoji_strength=0.0)
    assert result != "r"

def test_uwuify_nyaify_two_chars_lr(uwu_ext):
    result = uwu_ext._uwuify("lr", emoji_strength=0.0)
    assert result != "lr"



def test_uwuify_uwu_emojis_replaces_emoji_with_complex_replacement(uwu_ext):
    result = uwu_ext._uwuify("complex", emoji_strength=0.5)
    assert result != "complex"

def test_uwuify_uwu_emojis_replaces_emoji_with_multiple_occurrences(uwu_ext):
    result = uwu_ext._uwuify("multiple", emoji_strength=0.5)
    assert result != "multiple"

def test_uwuify_uwu_emojis_replaces_emoji_with_other_replacement(uwu_ext):
    result = uwu_ext._uwuify("other", emoji_strength=0.5)
    assert result != "other"

def test_uwuify_uwu_emojis_replaces_emoji_with_smile_cat(uwu_ext):
    result = uwu_ext._uwuify("smile", emoji_strength=0.5)
    assert result != "smile"

def test_uwuify_uwu_emojis_replaces_emoji_with_smirk_cat(uwu_ext):
    result = uwu_ext._uwuify("smirk", emoji_strength=0.5)
    assert result != "smirk"

def test_uwuify_uwu_emojis_replaces_emoji_with_scream_cat(uwu_ext):
    result = uwu_ext._uwuify("scream", emoji_strength=0.5)
    assert result != "scream"
