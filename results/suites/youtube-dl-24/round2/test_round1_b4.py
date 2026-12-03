import pytest
from youtube_dl.utils import _match_one

def test_match_one_int_comparison():
    assert _match_one('duration<=60', {'duration': 59}) is True
    assert _match_one('duration<=60', {'duration': 60}) is True
    assert _match_one('duration<=60', {'duration': 61}) is False
    assert _match_one('duration<60', {'duration': 59}) is True
    assert _match_one('duration<60', {'duration': 60}) is False
    assert _match_one('duration<60', {'duration': 61}) is False


def test_match_one_int_comparison_invalid():
    with pytest.raises(ValueError):
        _match_one('duration<=60', {'duration': 'abc'})



def test_match_one_string_comparison_invalid():
    with pytest.raises(ValueError):
        _match_one('title="Python"', {'title': 123})

def test_match_one_unary_operator():
    assert _match_one('duration', {'duration': 123}) is True
    assert _match_one('!duration', {'duration': None}) is True
    assert _match_one('!duration', {'duration': 123}) is False


