import pytest
from youtube_dl.utils import _match_one






def test_match_one_invalid_filesize():
    with pytest.raises(ValueError):
        _match_one('size>100X', {'size': '100X'})
    with pytest.raises(ValueError):
        _match_one('size>100', {'size': '100'})
    with pytest.raises(ValueError):
        _match_one('size>100', {'size': '100M'})

def test_match_one_unary_operators():
    assert _match_one('foo', {'foo': 'bar'}) is True
    assert _match_one('!foo', {'foo': 'bar'}) is False
    assert _match_one('foo', {'foo': None}) is False
    assert _match_one('!foo', {'foo': None}) is True

def test_match_one_unsupported_operator():
    with pytest.raises(ValueError):
        _match_one('foo%', {'foo': 123})
