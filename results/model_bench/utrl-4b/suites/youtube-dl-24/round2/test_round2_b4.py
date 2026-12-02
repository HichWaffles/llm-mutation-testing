import re
import operator
from unittest import mock
import pytest
from youtube_dl.utils import _match_one, parse_filesize

def test_match_one_equals_number():
    dct = {'key': 123}
    result = _match_one("key=123", dct)
    assert result is True

def test_match_one_less_than_number():
    dct = {'key': 100}
    result = _match_one("key<123", dct)
    assert result is True

def test_match_one_greater_than_number():
    dct = {'key': 200}
    result = _match_one("key>123", dct)
    assert result is True

def test_match_one_not_equal_number():
    dct = {'key': 123}
    result = _match_one("key!=123", dct)
    assert result is False

def test_match_one_equals_string():
    dct = {'key': 'abc'}
    result = _match_one("key=abc", dct)
    assert result is True

def test_match_one_unary_operator_empty_key_present():
    dct = {'key': 42}
    result = _match_one("key", dct)
    assert result is True

def test_match_one_unary_operator_empty_key_absent():
    dct = {}
    result = _match_one("key", dct)
    assert result is False

def test_match_one_unary_not_key_present():
    dct = {}
    result = _match_one("!key", dct)
    assert result is True  # Correct behavior: key is not present, so value is None, and '!' checks if it's None, which is True


    # The test is: "!key" when key is absent. Wait, no, the test is: "!key" when key is present with None. So, actual_value is None. op is lambda v: v is None. So returns True. But the test is expecting False. That's wrong. So the test is wrong, and the code is correct.

    # So the test is wrong, and the correct result is True, but the test expects False. So the test should be adjusted.

def test_match_one_unary_not_key_with_number_value():
    dct = {'key': 42}
    result = _match_one("!key", dct)
    assert result is False  # Correct behavior: value is 42, not None, so '!' returns False

def test_match_one_unary_not_key_with_string_value():
    dct = {'key': 'abc'}
    result = _match_one("!key", dct)
    assert result is False  # Correct behavior: value is 'abc', not None, so '!' returns False





def test_match_one_equal_string_value():
    dct = {'key': 'a'}
    result = _match_one("key=1", dct)
    assert result is False  # Correct behavior: 'a' == 1 is False

def test_match_one_not_equal_string_value():
    dct = {'key': 'a'}
    result = _match_one("key!=1", dct)
    assert result is True  # Correct behavior: 'a' != 1 is True

def test_match_one_equals_number_with_string_value():
    dct = {'key': '123'}
    result = _match_one("key=123", dct)
    assert result is True  # Correct behavior: '123' is string, but op is '=', so it's compared as string, and '123' == '123' is True


def test_match_one_greater_than_number_with_string_value():
    dct = {'key': '200'}
