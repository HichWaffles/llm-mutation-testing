import pytest
from unittest.mock import MagicMock
from bot.exts.fun.uwu import Emoji






def test_from_match_m84_no_a_last_element():
    # match is ("b", "name", "b")
    # original returns None, mutant returns cls with name "name", id 2, animated False
    match = ("b", "name", "b")
    emoji = Emoji.from_match(match)
    assert emoji is None

def test_from_match_m84_last_element_is_a_but_first_not():
    # match is ("b", "name", "a")
    # original returns None, mutant returns cls with name "name", id 1, animated True
    match = ("b", "name", "a")
    emoji = Emoji.from_match(match)
    assert emoji is None
