import pytest
from youtube_dl.utils import _match_one

def test_match_one_comparison_operators():
    assert _match_one('duration<100', {'duration': 99}) is True
    assert _match_one('duration<=100', {'duration': 100}) is True
    assert _match_one('duration>100', {'duration': 101}) is True
    assert _match_one('duration>=100', {'duration': 100}) is True
    assert _match_one('duration=100', {'duration': 100}) is True
    assert _match_one('duration!=100', {'duration': 99}) is True



def test_match_one_unary_operators():
    assert _match_one('duration', {'duration': 100}) is True
    assert _match_one('!duration', {'duration': None}) is True
    assert _match_one('!duration', {'duration': 100}) is False


def test_match_one_invalid_integer_value():
    with pytest.raises(ValueError):
        _match_one('duration<abc', {'duration': 100})

def test_match_one_invalid_string_value():
    with pytest.raises(ValueError):
        _match_one('duration<100', {'duration': 'example'})

