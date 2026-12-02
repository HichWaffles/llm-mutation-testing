import re
import operator
from unittest import mock
import pytest
from youtube_dl.utils import _match_one, parse_filesize

def test_match_one_equals_number():
    dct = {'a': 10}
    result = _match_one('a=10', dct)
    assert result is True

def test_match_one_less_than_number():
    dct = {'a': 5}
    result = _match_one('a<10', dct)
    assert result is True

def test_match_one_greater_than_number():
    dct = {'a': 15}
    result = _match_one('a>10', dct)
    assert result is True

def test_match_one_not_equal_number():
    dct = {'a': 5}
    result = _match_one('a!=10', dct)
    assert result is True

def test_match_one_equals_string():
    dct = {'a': 'test'}
    result = _match_one('a= test', dct)
    assert result is True

def test_match_one_unary_operator_empty_key():
    dct = {}
    with pytest.raises(ValueError):
        _match_one('', dct)

def test_match_one_unary_not_key_present():
    dct = {'a': 10}
    result = _match_one('!a', dct)
    assert result is False

def test_match_one_unary_not_key_absent():
    dct = {}
    result = _match_one('!a', dct)
    assert result is True

def test_match_one_unary_not_key_with_number_value():
    dct = {'a': 10}
    result = _match_one('!a', dct)
    assert result is False

def test_match_one_unary_not_key_with_string_value():
    dct = {'a': 'test'}
    result = _match_one('!a', dct)
    assert result is False



def test_match_one_less_than_string_value():
    dct = {'a': 'abc'}
    with pytest.raises(ValueError):
        _match_one('a<abc', dct)

def test_match_one_greater_than_string_value():
    dct = {'a': 'abc'}
    with pytest.raises(ValueError):
        _match_one('a>abc', dct)

def test_match_one_equal_string_value():
    dct = {'a': 'abc'}
    result = _match_one('a=abc', dct)
    assert result is True
