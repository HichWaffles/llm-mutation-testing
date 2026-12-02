import pytest
import operator
import re
import youtube_dl.utils
from youtube_dl.utils import _match_one, parse_filesize
from unittest import mock


def test_unary_operator_key_present():
    dct = {'key': 'value'}
    result = _match_one('key', dct)
    assert result is True

def test_unary_operator_key_not_present():
    dct = {}
    result = _match_one('key', dct)
    assert result is False

def test_unary_operator_not_key_present():
    dct = {'key': 'value'}
    result = _match_one('!key', dct)
    assert result is False

def test_unary_operator_not_key_not_present():
    dct = {}
    result = _match_one('!key', dct)
    assert result is True

def test_unary_operator_key_with_value():
    dct = {'key': 42}
    result = _match_one('key', dct)
    assert result is True

def test_comparison_operator_key_present():
    # The code does not handle '==', so this test is incorrect
    # The actual code will raise ValueError for 'key == 10'
    with pytest.raises(ValueError) as exc:
        _match_one('key == 10', {'key': 10})
    assert str(exc.value) == "Invalid filter part 'key == 10'"


def test_comparison_operator_key_present_with_str():
    # The code may not handle 'key == "abc"' correctly
    with pytest.raises(ValueError) as exc:
        _match_one('key == "abc"', {'key': 'abc'})
