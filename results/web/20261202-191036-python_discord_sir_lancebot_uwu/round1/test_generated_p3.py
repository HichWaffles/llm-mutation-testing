import pytest
from bot.exts.fun.uwu import Emoji
from typing import Optional, Tuple

def test_from_match_none():
    match = None
    result = Emoji.from_match(match)
    assert result is None

def test_from_match_length_2():
    match = ("a", "name")
    result = Emoji.from_match(match)
    assert result is None

def test_from_match_length_3_but_third_not_decimal():
    match = ("a", "name", "abc")
    result = Emoji.from_match(match)
    assert result is None

def test_from_match_length_3_third_decimal_first_is_a():
    match = ("a", "name", "123")
    result = Emoji.from_match(match)
    assert result is not None
    assert isinstance(result, Emoji)

def test_from_match_length_3_third_decimal_first_not_a():
    match = ("b", "name", "123")
    result = Emoji.from_match(match)
    assert result is not None
    assert isinstance(result, Emoji)

def test_from_match_length_3_third_decimal_first_is_a_with_other_values():
    match = ("a", "test", "456")
    result = Emoji.from_match(match)
    assert result is not None
    assert isinstance(result, Emoji)

def test_from_match_length_3_third_decimal_first_is_a_with_empty_name():
    match = ("a", "", "123")
    result = Emoji.from_match(match)
    assert result is not None
    assert isinstance(result, Emoji)

def test_from_match_length_3_third_decimal_first_is_a_with_non_decimal_id():
    match = ("a", "name", "abc123")
    result = Emoji.from_match(match)
    assert result is None

def test_from_match_length_3_third_decimal_first_is_a_with_id_as_string():
    match = ("a", "name", "0")
    result = Emoji.from_match(match)
    assert result is not None
    assert isinstance(result, Emoji)

def test_from_match_length_3_third_decimal_first_is_a_with_id_as_string_and_other_chars():
    match = ("a", "name", "12a")
    result = Emoji.from_match(match)
    assert result is None
