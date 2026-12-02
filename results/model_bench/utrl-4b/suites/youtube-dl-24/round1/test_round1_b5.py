import re
import operator
from unittest import mock
import pytest
from youtube_dl.utils import _match_one, parse_filesize


def test_match_one_equals_number():
    dct = {'key': 100}
    result = _match_one("key=100", dct)
    assert result is True

def test_match_one_less_than_number():
    dct = {'key': 50}
    result = _match_one("key<100", dct)
    assert result is True

def test_match_one_greater_than_number():
    dct = {'key': 200}
    result = _match_one("key>100", dct)
    assert result is True

def test_match_one_not_equal_number():
    dct = {'key': 100}
    result = _match_one("key!=100", dct)
    assert result is False

def test_match_one_equals_string():
    dct = {'key': 'abc'}
    result = _match_one("key=abc", dct)
    assert result is True
