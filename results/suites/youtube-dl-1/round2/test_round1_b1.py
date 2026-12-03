import pytest
import operator
import re
from youtube_dl.utils import _match_one, parse_filesize

def test_match_one_comparison_operators():
    assert _match_one('age<30', {'age': 25}) is True
    assert _match_one('age<=30', {'age': 30}) is True
    assert _match_one('age>30', {'age': 35}) is True
    assert _match_one('age>=30', {'age': 30}) is True
    assert _match_one('age=30', {'age': 30}) is True
    assert _match_one('age!=30', {'age': 25}) is True
    with pytest.raises(ValueError):
        _match_one('age<30', {'age': 'twenty-five'})

def test_match_one_unary_operators():
    assert _match_one('active', {'active': True}) is True
    assert _match_one('!active', {'active': False}) is True
    assert _match_one('active', {'active': False}) is False
    assert _match_one('!active', {'active': True}) is False






def test_match_one_none_inclusive_with_string():
    with pytest.raises(ValueError):
        _match_one('age<30?', {'age': 'thirty'})
    with pytest.raises(ValueError):
        _match_one('age>30?', {'age': 'twenty-nine'})
    with pytest.raises(ValueError):
        _match_one('age=30?', {'age': 'thirty'})
    with pytest.raises(ValueError):
        _match_one('age!=30?', {'age': 'twenty-nine'})


def test_match_one_parse_filesize_with_string():
    with pytest.raises(ValueError):
        _match_one('size<100M', {'size': 'one hundred megabytes'})
