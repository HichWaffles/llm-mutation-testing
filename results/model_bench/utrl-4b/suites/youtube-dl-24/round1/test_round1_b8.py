import re
import operator
from unittest import mock
import pytest
from youtube_dl.utils import _match_one, parse_filesize

def test_match_one_less_than_string_value():
    filter_part = "key<value"
    dct = {'key': 'abc'}
    with pytest.raises(ValueError) as exc:
        _match_one(filter_part, dct)
    expected_msg = "Operator < does not support string values!"
    assert str(exc.value) == expected_msg

def test_match_one_greater_than_string_value():
    filter_part = "key>value"
    dct = {'key': 'abc'}
    with pytest.raises(ValueError) as exc:
        _match_one(filter_part, dct)
    expected_msg = "Operator > does not support string values!"
    assert str(exc.value) == expected_msg

def test_match_one_equal_string_value():
    filter_part = "key=abc"
    dct = {'key': 'abc'}
    result = _match_one(filter_part, dct)
    assert result is True  # operator.eq checks if actual_value == comparison_value (string 'abc' vs 'abc')

def test_match_one_not_equal_string_value():
    filter_part = "key!=abc"
    dct = {'key': 'abc'}
    result = _match_one(filter_part, dct)
    assert not result  # operator.ne checks if 'abc' != 'abc' is False, but wait, the actual code may have different logic

def test_match_one_equal_number_value():
    filter_part = "key=42"
    dct = {'key': 42}
    result = _match_one(filter_part, dct)
    assert result is True  # 42 == 42

def test_match_one_not_equal_number_value():
    filter_part = "key!=42"
    dct = {'key': 42}
    result = _match_one(filter_part, dct)
    assert not result  # 42 != 42 is False, so operator.ne(42, 42) is False. So the result is False.

def test_match_one_unary_empty_key_present():
    filter_part = "key"
    dct = {'key': 42}
    result = _match_one(filter_part, dct)
    assert result is True  # operator is empty, returns v is not None, which is True

def test_match_one_unary_empty_key_absent():
    filter_part = "key"
    dct = {}
    result = _match_one(filter_part, dct)
    assert not result  # operator is empty, returns v is not None, which is False

def test_match_one_unary_not_key_present():
    filter_part = "!key"
    dct = {'key': 42}
    result = _match_one(filter_part, dct)
    assert not result  # operator is '!', returns v is None, which is False

def test_match_one_unary_not_key_absent():
    filter_part = "!key"
    dct = {}
    result = _match_one(filter_part, dct)
    assert result is True  # operator is '!', returns v is None, which is True (since None is None)

def test_match_one_unary_not_key_with_number_value():
    filter_part = "!key"
    dct = {'key': 42}
    result = _match_one(filter_part, dct)
    assert not result  # operator is '!', returns v is None, which is False (42 is not None)

def test_match_one_unary_not_key_with_string_value():
    filter_part = "!key"
    dct = {'key': 'abc'}
    result = _match_one(filter_part, dct)
    assert not result  # operator is '!', returns v is None, which is False (since 'abc' is not None)
