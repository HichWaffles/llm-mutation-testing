import re
import operator
from unittest import mock
import pytest
from youtube_dl.utils import _match_one, parse_filesize

def test_match_one_equals_number():
    dct = {'key': 100}
    result = _match_one('key = 100', dct)
    assert result is True

def test_match_one_less_than_number():
    dct = {'key': 99}
    result = _match_one('key < 100', dct)
    assert result is True

def test_match_one_greater_than_number():
    dct = {'key': 101}
    result = _match_one('key > 100', dct)
    assert result is True

def test_match_one_not_equal_number():
    dct = {'key': 100}
    result = _match_one('key != 100', dct)
    assert result is False

def test_match_one_equals_string():
    dct = {'key': 'abc'}
    result = _match_one('key = abc', dct)
    assert result is True

def test_match_one_unary_operator_empty_key():
    dct = {}
    with pytest.raises(ValueError):
        _match_one('', dct)

def test_match_one_unary_not_key_present():
    dct = {'key': 'value'}
    result = _match_one('!key', dct)
    assert result is False

def test_match_one_unary_not_key_absent():
    dct = {}
    result = _match_one('!key', dct)
    assert result is True

def test_match_one_unary_not_key_with_number_value():
    dct = {'key': 42}
    result = _match_one('!key', dct)
    assert result is False

def test_match_one_unary_not_key_with_string_value():
    dct = {'key': '42'}
    result = _match_one('!key', dct)
    assert result is False



def test_match_one_less_than_string_value():
    dct = {'key': 'abc'}
    with pytest.raises(ValueError):
        _match_one('key < abc', dct)

def test_match_one_greater_than_string_value():
    dct = {'key': 'abc'}
    with pytest.raises(ValueError):
        _match_one('key > abc', dct)

def test_match_one_equal_string_value():
    dct = {'key': 'abc'}
    result = _match_one('key = abc', dct)
    assert result is True

def test_match_one_not_equal_string_value():
    dct = {'key': 'abc'}
    result = _match_one('key != abc', dct)
    assert result is False

def test_match_one_equal_number_value():
    dct = {'key': 100}
    result = _match_one('key = 100', dct)
    assert result is True

def test_match_one_not_equal_number_value():
    dct = {'key': 100}
    result = _match_one('key != 100', dct)
    assert result is False



def test_match_one_unary_not_key_with_value_present():
    dct = {'key': 42}
    result = _match_one('!key', dct)
    assert result is False

def test_match_one_unary_not_key_with_value_none():
    dct = {'key': None}
    result = _match_one('!key', dct)
    assert result is True


def test_match_one_unary_operator_empty_key_with_value_none():
    dct = {'': None}
