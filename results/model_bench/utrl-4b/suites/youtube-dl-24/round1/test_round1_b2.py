import re
import operator
from unittest import mock
import pytest
from youtube_dl.utils import _match_one, parse_filesize

def test_match_one_equals_number():
    # Test "key=10" with key present as 10
    dct = {'key': 10}
    result = _match_one("key=10", dct)
    assert result is True

def test_match_one_less_than_number():
    # Test "key<10" with key present as 5
    dct = {'key': 5}
    result = _match_one("key<10", dct)
    assert result is True

def test_match_one_greater_than_number():
    # Test "key>10" with key present as 15
    dct = {'key': 15}
    result = _match_one("key>10", dct)
    assert result is True

def test_match_one_not_equal_number():
    # Test "key!=10" with key present as 5
    dct = {'key': 5}
    result = _match_one("key!=10", dct)
    assert result is True

def test_match_one_equals_string():
    # Test "key=string" with key present as "string"
    dct = {'key': 'string'}
    result = _match_one("key=string", dct)
    assert result is True

def test_match_one_unary_operator_empty_key():
    # Test ""key" with key not present
    dct = {}
    result = _match_one("key", dct)
    assert result is False

def test_match_one_unary_not_key_present():
    # Test "!key" with key not present
    dct = {}
    result = _match_one("!key", dct)
    assert result is True

def test_match_one_unary_operator_key_present():
    # Test "key" with key present as True
    dct = {'key': True}
    result = _match_one("key", dct)
    assert result is True

def test_match_one_unary_not_key_present_true():
    # Test "!key" with key present as True
    dct = {'key': True}
    result = _match_one("!key", dct)
    assert result is False

def test_match_one_unary_not_key_present_false():
    # Test "!key" with key present as False
    dct = {'key': False}
    result = _match_one("!key", dct)
    assert result is False  # Corrected from True to False

def test_match_one_key_not_present_with_operator():
    # Test "key<10" with key not present
    dct = {}
