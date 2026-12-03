import pytest
import operator
import re
from youtube_dl.utils import _match_one, parse_filesize



def test_match_one_string_comparison():
    assert _match_one('foo="bar"', {'foo': 'bar'}) is True
    assert _match_one('foo="bar"', {'foo': 'baz'}) is False
    assert _match_one('foo!=bar', {'foo': 'bar'}) is False
    assert _match_one('foo!=bar', {'foo': 'baz'}) is True

def test_match_one_integer_comparison():
    assert _match_one('foo>10', {'foo': 15}) is True
    assert _match_one('foo>10', {'foo': 5}) is False
    assert _match_one('foo>=10', {'foo': 10}) is True
    assert _match_one('foo<=10', {'foo': 10}) is True
    assert _match_one('foo<10', {'foo': 5}) is True
    assert _match_one('foo!=10', {'foo': 10}) is False



def test_match_one_invalid_integer_value():
    with pytest.raises(ValueError):
        _match_one('foo>abc', {'foo': 10})



