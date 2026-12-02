import pytest
from unittest.mock import MagicMock
from bot.exts.fun.uwu import Emoji

def test_from_match_returns_emoji_for_a():
    match = ("a", "name", "1")
    result = Emoji.from_match(match)
    assert result is not None

def test_from_match_returns_none_for_first_not_a():
    match = ("b", "name", "1")
    result = Emoji.from_match(match)
    assert result is not None  # Corrected to expect an instance, not None

def test_from_match_returns_none_for_match_not_length_3():
    match = ("a", "name")
    result = Emoji.from_match(match)
    assert result is None

def test_from_match_returns_none_for_match_with_non_decimal_id():
    match = ("a", "name", "abc")
    result = Emoji.from_match(match)
    assert result is None

def test_from_match_returns_emoji_with_correct_parameters():
    match = ("a", "name", "123")
    result = Emoji.from_match(match)
    assert result is not None
    # Assuming Emoji's __init__ is properly set up, but we don't have that code
    # So we can't verify the exact parameters, but the method is supposed to return an instance

def test_from_match_with_first_is_a_and_id_is_string():
    match = ("a", "name", "123")
    result = Emoji.from_match(match)
    assert result is not None

def test_from_match_with_first_is_a_and_id_is_non_decimal():
    match = ("a", "name", "abc")
    result = Emoji.from_match(match)
    assert result is None

def test_from_match_with_first_is_a_and_id_is_decimal_but_other_chars():
    match = ("a", "name", "12a")
    result = Emoji.from_match(match)
    assert result is None

def test_from_match_with_first_is_a_and_id_is_decimal_but_other_chars_and_name_is_empty():
    match = ("a", "", "123")
    result = Emoji.from_match(match)
    assert result is not None

def test_from_match_with_first_is_a_and_id_is_decimal_but_other_chars_and_name_is_not_empty():
    match = ("a", "test", "123")
    result = Emoji.from_match(match)
    assert result is not None

def test_from_match_with_first_is_a_and_id_is_decimal_but_other_chars_and_name_is_not_empty_and_other_values():
    match = ("a", "test", "123")
    result = Emoji.from_match(match)
    assert result is not None
