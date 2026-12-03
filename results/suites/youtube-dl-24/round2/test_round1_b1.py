import pytest
from youtube_dl.utils import _match_one, parse_filesize

def test_match_one_comparison_operators():
    assert _match_one('size<100', {'size': 50}) is True
    assert _match_one('size<=100', {'size': 100}) is True
    assert _match_one('size>100', {'size': 150}) is True
    assert _match_one('size>=100', {'size': 100}) is True
    assert _match_one('size=100', {'size': 100}) is True
    assert _match_one('size!=100', {'size': 50}) is True
    assert _match_one('size!=100', {'size': 100}) is False

def test_match_one_comparison_operators_invalid():
    with pytest.raises(ValueError):
        _match_one('XX<XX', {'size': 50})
    with pytest.raises(ValueError):
        _match_one('XX<=XX', {'size': 100})
    with pytest.raises(ValueError):
        _match_one('XX>XX', {'size': 150})
    with pytest.raises(ValueError):
        _match_one('XX>=XX', {'size': 100})
    with pytest.raises(ValueError):
        _match_one('XX=XX', {'size': 100})
    with pytest.raises(ValueError):
        _match_one('XX!=XX', {'size': 50})



def test_match_one_unary_operators():
    assert _match_one('size', {'size': 100}) is True
    assert _match_one('!size', {'size': None}) is True
    assert _match_one('!size', {'size': 100}) is False

def test_match_one_unary_operators_invalid():
    with pytest.raises(ValueError):
        _match_one('XX', {'size': 100})

def test_match_one_invalid_filter_part():
    with pytest.raises(ValueError):
        _match_one('XX', {'size': 100})



def test_match_one_parse_filesize_none():
    assert parse_filesize(None) is None
