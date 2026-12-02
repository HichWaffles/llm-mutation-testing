import pytest
from youtube_dl.utils import _match_one

def test_match_one_comparison_operators():
    assert _match_one('duration<=60', {'duration': 59}) is True
    assert _match_one('duration<=60', {'duration': 60}) is True
    assert _match_one('duration<=60', {'duration': 61}) is False
    assert _match_one('duration<60', {'duration': 59}) is True
    assert _match_one('duration<60', {'duration': 60}) is False
    assert _match_one('duration<60', {'duration': 61}) is False
    assert _match_one('duration>=60', {'duration': 59}) is False
    assert _match_one('duration>=60', {'duration': 60}) is True
    assert _match_one('duration>=60', {'duration': 61}) is True
    assert _match_one('duration>60', {'duration': 59}) is False
    assert _match_one('duration>60', {'duration': 60}) is False
    assert _match_one('duration>60', {'duration': 61}) is True
    assert _match_one('duration!=60', {'duration': 59}) is True
    assert _match_one('duration!=60', {'duration': 60}) is False
    assert _match_one('duration!=60', {'duration': 61}) is True

def test_match_one_unary_operators():
    assert _match_one('id', {'id': 123}) is True
    assert _match_one('!id', {'id': 123}) is False
    assert _match_one('!id', {'id': None}) is True
    assert _match_one('id', {'id': None}) is False






def test_match_one_invalid_operator():
    with pytest.raises(ValueError):
        _match_one('duration^60', {})


def test_match_one_string_as_int():
    assert _match_one('duration=100', {'duration': '100'}) is True
    assert _match_one('duration!=100', {'duration': '100'}) is False

