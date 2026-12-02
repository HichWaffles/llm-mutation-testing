import re
import operator
from unittest import mock
import pytest
from youtube_dl.utils import _match_one, parse_filesize


def test_match_one_equals_number():
    # Filter part is 'duration=30', dict has duration=30
    dct = {'duration': 30}
    result = _match_one('duration=30', dct)
    assert isinstance(result, bool)
    assert result == True

def test_match_one_less_than_number():
    # Filter part is 'duration<40', dict has duration=35
    dct = {'duration': 35}
    result = _match_one('duration<40', dct)
    assert result == True
    # Now with value 41, should return False
    dct['duration'] = 41
    result = _match_one('duration<40', dct)
    assert not result

def test_match_one_greater_than_number():
    # Filter part is 'duration>20', dict has duration=25
    dct = {'duration': 25}
    result = _match_one('duration>20', dct)
    assert result == True
    # With 19: returns false
    dct['duration'] = 19
    result = _match_one('duration>20', dct)
    assert not result

def test_match_one_not_equal_number():
    # Filter part is 'title!=test', title is "test"
    dct = {'title': 'test'}
    result = _match_one('title!=test', dct)
    assert not result
    # If it's something else like 'abc'
    dct['title'] = 'abc'
    result = _match_one('title!=test', dct)
    assert result == True

def test_match_one_equals_string():
    # Filter part is 'title=test', title is string 'test'
    dct = {'title': 'test'}
    result = _match_one('title=test', dct)
    assert result == True
    # Now with value 'tset' should be False
    dct['title'] = 'tset'
    result = _match_one('title=test', dct)
    assert not result

def test_match_one_unary_operator_empty_key():
    # Unary operator, no op and key. Like just 'key'
    # Check if key exists (e.g., present) or not.
    # For example, filter_part='title' -> check that title is not None
    dct = {}
    result = _match_one('title', dct)
    assert isinstance(result, bool)
    assert not result  # since actual_value is none, and op is lambda v: v is not None => false.

    dct = {'title': 42}
    result = _match_one('title', dct)
    assert result == True  # because it's not None.

def test_match_one_unary_not_key_present():
    # "!title" where title is missing returns true? Let's see:
    # operator is !, so function is lambda v: v is None
    # when key is absent, actual_value is None → op(None) is True
    result = _match_one("!title", {})
    assert result == True

    # If title is present with value "abc"
    dict_val = {"title": "abc"}
    result = _match_one("!title", dict_val)
    assert result == False  # because value is not None.
