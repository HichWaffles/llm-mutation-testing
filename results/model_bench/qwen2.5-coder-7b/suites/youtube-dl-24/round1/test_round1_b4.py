import pytest
from youtube_dl.utils import _match_one

def test_match_one_comparison_operators():
    assert _match_one('duration <= 100', {'duration': 90}) is True
    assert _match_one('duration <= 100', {'duration': 100}) is True
    assert _match_one('duration <= 100', {'duration': 101}) is False
    assert _match_one('duration >= 100', {'duration': 90}) is False
    assert _match_one('duration >= 100', {'duration': 100}) is True
    assert _match_one('duration >= 100', {'duration': 101}) is True
    assert _match_one('duration = 100', {'duration': 100}) is True
    assert _match_one('duration = 100', {'duration': 90}) is False
    assert _match_one('duration = 100', {'duration': 101}) is False
    assert _match_one('duration != 100', {'duration': 90}) is True
    assert _match_one('duration != 100', {'duration': 100}) is False
    assert _match_one('duration != 100', {'duration': 101}) is True



def test_match_one_unary_operators():
    assert _match_one('duration', {'duration': 100}) is True
    assert _match_one('!duration', {'duration': 100}) is False
    assert _match_one('!duration', {'duration': None}) is True


def test_match_one_invalid_integer_value():
    with pytest.raises(ValueError):
        _match_one('duration = 100B', {})

def test_match_one_invalid_comparison_operator():
    with pytest.raises(ValueError):
        _match_one('duration = 100%', {})

def test_match_one_invalid_comparison_operator_string():
    with pytest.raises(ValueError):
        _match_one('duration != "test"', {'duration': 100})

def test_match_one_invalid_comparison_operator_none_inclusive():
    with pytest.raises(ValueError):
        _match_one('duration = 100?', {'duration': None})

def test_match_one_invalid_comparison_operator_string_none_inclusive():
    with pytest.raises(ValueError):
        _match_one('duration != "test"?', {'duration': 100})
