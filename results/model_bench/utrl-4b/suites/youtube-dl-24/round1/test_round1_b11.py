import pytest
import operator
import re
import youtube_dl.utils
from youtube_dl.utils import _match_one, parse_filesize
from unittest import mock


def test_match_one_unary_operator_key_present():
    # Test 'key' with key present
    dct = {'key': 42}
    result = _match_one('key', dct)
    assert result is True

    # Test '!key' with key present
    result = _match_one('!key', dct)
    assert result is False

def test_match_one_unary_operator_key_not_present():
    # Test 'key' with key not present
    dct = {}
    result = _match_one('key', dct)
    assert result is False

    # Test '!key' with key not present
    result = _match_one('!key', dct)
    assert result is True

def test_match_one_unary_operator_not_key_present():
    # Test '!key' with key not present
    dct = {}
    result = _match_one('!key', dct)
    assert result is True

    # Test '!key' with key present
    dct = {'key': 42}
    result = _match_one('!key', dct)
    assert result is False

def test_match_one_unary_operator_not_key_present_with_value():
    # Test '!key' with key present and value is None
    dct = {'key': None}
    result = _match_one('!key', dct)
    assert result is True

def test_match_one_unary_operator_key_with_value():
    # Test 'key=1' with key present as 1
    dct = {'key': 1}
    result = _match_one('key=1', dct)
    assert result is True

    # Test 'key=1' with key present as 2
    dct = {'key': 2}
    result = _match_one('key=1', dct)
    assert result is False




