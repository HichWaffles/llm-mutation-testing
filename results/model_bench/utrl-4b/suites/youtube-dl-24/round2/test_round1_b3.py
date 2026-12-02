import re
import operator
from unittest import mock
import pytest
from youtube_dl.utils import _match_one, parse_filesize

def test_match_one_equals_number():
    dct = {'key': 1}
    result = _match_one("key=1", dct)
    assert result is True

def test_match_one_less_than_number():
    dct = {'key': 2}
    result = _match_one("key<1", dct)
    assert result is False

def test_match_one_greater_than_number():
    dct = {'key': 0}
    result = _match_one("key>1", dct)
    assert result is False

def test_match_one_not_equal_number():
    dct = {'key': 1}
    result = _match_one("key!=1", dct)
    assert result is False

def test_match_one_equals_string():
    dct = {'key': 'a'}
    result = _match_one("key= a", dct)
    assert result is True

def test_match_one_unary_operator_empty_key():
    dct = {}
    result = _match_one("key", dct)
    assert result is False

def test_match_one_unary_operator_empty_key_with_none():
    dct = {'key': None}
    result = _match_one("key", dct)
    assert result is False

def test_match_one_unary_not_key_present():
    dct = {'key': 'value'}
    result = _match_one("!key", dct)
    assert result is False

def test_match_one_unary_not_key_not_present():
    dct = {}
    result = _match_one("!key", dct)
    assert result is True
