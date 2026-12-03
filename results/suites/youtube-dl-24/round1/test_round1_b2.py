import pytest
from youtube_dl.utils import _match_one

def test_match_one_comparison_operators():
    assert _match_one('duration >= 100', {'duration': 150}) is True
    assert _match_one('duration >= 100', {'duration': 50}) is False
    assert _match_one('duration <= 100', {'duration': 50}) is True
    assert _match_one('duration <= 100', {'duration': 150}) is False
    assert _match_one('duration > 100', {'duration': 150}) is True
    assert _match_one('duration > 100', {'duration': 50}) is False
    assert _match_one('duration < 100', {'duration': 50}) is True
    assert _match_one('duration < 100', {'duration': 150}) is False
    assert _match_one('duration = 100', {'duration': 100}) is True
    assert _match_one('duration = 100', {'duration': 50}) is False
    assert _match_one('duration != 100', {'duration': 50}) is True
    assert _match_one('duration != 100', {'duration': 100}) is False

def test_match_one_unary_operators():
    assert _match_one('duration', {'duration': 100}) is True
    assert _match_one('!duration', {'duration': 100}) is False
    assert _match_one('!duration', {}) is True




def test_match_one_unsupported_operator():
    with pytest.raises(ValueError):
        _match_one('duration ** 100', {'duration': 100})


