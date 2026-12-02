import pytest
from youtube_dl.utils import _match_one

def test_match_one_comparison_operators():
    assert _match_one('duration>=300', {'duration': 300}) is True
    assert _match_one('duration>=300', {'duration': 299}) is False
    assert _match_one('duration<=300', {'duration': 300}) is True
    assert _match_one('duration<=300', {'duration': 301}) is False
    assert _match_one('duration>300', {'duration': 301}) is True
    assert _match_one('duration>300', {'duration': 300}) is False
    assert _match_one('duration<300', {'duration': 299}) is True
    assert _match_one('duration<300', {'duration': 300}) is False
    assert _match_one('duration!=300', {'duration': 299}) is True
    assert _match_one('duration!=300', {'duration': 300}) is False
    assert _match_one('duration=300', {'duration': 300}) is True
    assert _match_one('duration=300', {'duration': 299}) is False

def test_match_one_unary_operators():
    assert _match_one('duration', {'duration': 300}) is True
    assert _match_one('!duration', {'duration': None}) is True
    assert _match_one('!duration', {'duration': 300}) is False



def test_match_one_invalid_operator():
    with pytest.raises(ValueError):
        _match_one('duration==300', {'duration': 300})



def test_match_one_case_insensitive_operator():
    assert _match_one('duration=300', {'duration': 300}) is True
    assert _match_one('duration=300', {'duration': 299}) is False
    assert _match_one('duration!=300', {'duration': 299}) is True
    assert _match_one('duration!=300', {'duration': 300}) is False

def test_match_one_case_insensitive_unary_operator():
    assert _match_one('duration', {'duration': 300}) is True
    assert _match_one('!duration', {'duration': None}) is True
    assert _match_one('!duration', {'duration': 300}) is False


