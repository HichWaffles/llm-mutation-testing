import re
import operator
from unittest import mock
import pytest
from youtube_dl.utils import _match_one, parse_filesize

def test_match_one_equals_number():
    dct = {'key': 10}
    filter_part = 'key=10'
    result = _match_one(filter_part, dct)
    assert result is True

def test_match_one_less_than_number():
    dct = {'key': 5}
    filter_part = 'key<10'
    result = _match_one(filter_part, dct)
    assert result is True

def test_match_one_greater_than_number():
    dct = {'key': 15}
    filter_part = 'key>10'
    result = _match_one(filter_part, dct)
    assert result is True

def test_match_one_not_equal_number():
    dct = {'key': 10}
    filter_part = 'key!=11'
    result = _match_one(filter_part, dct)
    assert result is True

def test_match_one_equals_string():
    dct = {'key': 'test'}
    filter_part = 'key=test'
    result = _match_one(filter_part, dct)
    assert result is True
