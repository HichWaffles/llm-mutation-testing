import pytest
from unittest.mock import Mock, patch
from bot.exts.fun.uwu import Uwu
import re


def test_stutter_replace_no_change():
    """Test when strength is 0.0, no replacement occurs."""
    mock_match = Mock()
    mock_match.group.return_value = "l"
    uwu = Uwu(bot=None)
    result = uwu._stutter_replace(mock_match, strength=0.0)
    assert result == "l"


def test_stutter_replace_with_strength_one():
    """Test with strength 1.0 on 'l' should return 'l-l'. """
    mock_match = Mock()
    mock_match.group.return_value = "l"
    uwu = Uwu(bot=None)

    # Patch to always return value less than 1.0, e.g., 0.0
    with patch('random.random', return_value=0.0):
        result = uwu._stutter_replace(mock_match, strength=1.0)
        expected_result = f"{mock_match.group()}-{mock_match.group()[-1]}"
        assert result == expected_result




# The previous test had a wrong setup where the mocked value was not float but boolean.



def test_stutter_replace_with_two_chars():
    """Test with match string 'aa' and strength 0.0 should return 'aa'. """
    mock_match = Mock()
    mock_match.group.return_value = "aa"
    uwu = Uwu(bot=None)
    result = uwu._stutter_replace(mock_match, strength=0.0)
    assert result == "aa"


def test_stutter_replace_with_two_chars_strength_one():
    """Test with match string 'aa' and strength 1.0, expects 'aa-a'"""
    mock_match = Mock()
    mock_match.group.return_value = "aa"
    uwu = Uwu(bot=None)

    with patch('random.random', return_value=0.0):  # value <1.0 so replace happens
        result = uwu._stutter_replace(mock_match, strength=1.0)
        expected = f"aa-{mock_match.group()[-1]}"  # last char is a
        assert result == expected
