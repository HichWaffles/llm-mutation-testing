import re
from unittest.mock import AsyncMock, MagicMock
from bot.exts.fun.uwu import Uwu, REGEX_NYA, SUBSTITUTE_NYA

def test_nyaify_empty_input():
    uwu = Uwu(MagicMock())
    result = uwu._nyaify("")
    assert result == ""

def test_nyaify_single_char_not_match():
    uwu = Uwu(MagicMock())
    # Test 'n' -> doesn't match because needs at least two characters after 'n'
    result = uwu._nyaify("n")
    assert result == "n"

def test_nyaify_single_char_l():
    uwu = Uwu(MagicMock())
    result = uwu._nyaify("l")
    assert result == "l"

def test_nyaify_single_char_r():
    uwu = Uwu(MagicMock())
    result = uwu._nyaify("r")
    assert result == "r"

def test_nyaify_two_chars_lr():
    uwu = Uwu(MagicMock())
    input_str = "lr"
    result = uwu._nyaify(input_str)
    assert result == "lr"  # n is not present; no substitution occurs
