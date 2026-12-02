import pytest
from unittest.mock import MagicMock
from bot.exts.fun.uwu import Emoji

def test_from_match_returns_emoji_with_correct_parameters():
    match = ("a", "name", "123")
    emoji = Emoji.from_match(match)
    assert emoji is not None
    assert emoji.name == "name"
    assert emoji.uid == 123
    assert emoji.animated is True

def test_from_match_returns_emoji_with_correct_parameters_with_empty_name():
    match = ("a", "", "123")
    emoji = Emoji.from_match(match)
    assert emoji is not None
    assert emoji.name == ""
    assert emoji.uid == 123
    assert emoji.animated is True

def test_from_match_returns_emoji_with_animated_false_for_first_not_a():
    match = ("b", "name", "123")
    emoji = Emoji.from_match(match)
    assert emoji is not None
    assert emoji.name == "name"
    assert emoji.uid == 123
    assert emoji.animated is False

def test_from_match_returns_none_for_match_not_length_3():
    match = ("a", "name", "123", "extra")
    emoji = Emoji.from_match(match)
    assert emoji is None

def test_from_match_returns_none_for_match_with_non_decimal_id():
    match = ("a", "name", "abc")
    emoji = Emoji.from_match(match)
    assert emoji is None


def test_from_match_returns_none_for_match_with_non_decimal_id_and_invalid_length():
    match = ("a", "name", "abc", "extra")
    emoji = Emoji.from_match(match)
    assert emoji is None
