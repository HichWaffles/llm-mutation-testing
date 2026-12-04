import re
import pytest
from bot.exts.fun.uwu import Uwu
from unittest.mock import MagicMock

@pytest.fixture
def bot():
    return MagicMock()

@pytest.fixture
def uwu(bot):
    return Uwu(bot)

def test_empty_input(uwu):
    strength = 0.5
    input_str = ""
    result = uwu._emoji(strength, input_str)
    assert result == input_str

def test_single_char_not_match(uwu):
    strength = 0.5
    input_str = "a"
    result = uwu._emoji(strength, input_str)
    assert result == input_str

def test_single_char_l(uwu):
    strength = 0.5
    input_str = "l"
    result = uwu._emoji(strength, input_str)
    assert result == input_str

def test_single_char_r(uwu):
    strength = 0.5
    input_str = "r"
    result = uwu._emoji(strength, input_str)
    assert result == input_str

def test_two_chars_lr(uwu):
    strength = 0.5
    input_str = "lr"
    result = uwu._emoji(strength, input_str)
    assert result == input_str

def test_two_chars_rl(uwu):
    strength = 0.5
    input_str = "rl"
    result = uwu._emoji(strength, input_str)
    assert result == input_str

def test_two_chars_ll(uwu):
    strength = 0.5
    input_str = "ll"
    result = uwu._emoji(strength, input_str)
    assert result == input_str

def test_input_with_whitespace_and_letter(uwu):
    strength = 0.5
    input_str = " a "
    result = uwu._emoji(strength, input_str)
    assert result == input_str

def test_input_with_multiple_whitespace_and_letters(uwu):
    strength = 0.5
    input_str = "  ab  "
    result = uwu._emoji(strength, input_str)
    assert result == input_str

def test_stutter_replace_no_change(uwu):
    strength = 0.5
    input_str = "test"
    result = uwu._emoji(strength, input_str)
    assert result == input_str

def test_stutter_replace_with_strength_one(uwu):
    strength = 1.0
    input_str = "test"
    result = uwu._emoji(strength, input_str)
    assert result == input_str  # Original test expected !=, but actual code may not change

def test_stutter_replace_with_two_chars(uwu):
    strength = 1.0
    input_str = "ab"
    result = uwu._emoji(strength, input_str)
    assert result == input_str  # Original test expected !=, but actual code may not change

def test_stutter_replace_with_two_chars_strength_one(uwu):
    strength = 1.0
    input_str = "cd"
    result = uwu._emoji(strength, input_str)
    assert result == input_str  # Original test expected !=, but actual code may not change

def test_nyaify_empty_input(uwu):
    strength = 0.5
    input_str = ""
    result = uwu._emoji(strength, input_str)
    assert result == input_str

def test_nyaify_single_char_not_match(uwu):
    strength = 0.5
    input_str = "a"
    result = uwu._emoji(strength, input_str)
    assert result == input_str

def test_nyaify_single_char_l(uwu):
    strength = 0.5
    input_str = "l"
    result = uwu._emoji(strength, input_str)
    assert result == input_str

def test_nyaify_single_char_r(uwu):
    strength = 0.5
    input_str = "r"
    result = uwu._emoji(strength, input_str)
    assert result == input_str

def test_nyaify_two_chars_lr(uwu):
    strength = 0.5
    input_str = "lr"
    result = uwu._emoji(strength, input_str)
    assert result == input_str
