import re
import operator
from unittest import mock
import pytest
from youtube_dl.utils import _match_one, parse_filesize

def test_match_one_equals_number():
    dct = {'key': 10}
    result = _match_one('key=10', dct)
    assert result is True

def test_match_one_less_than_number():
    dct = {'key': 5}
    result = _match_one('key<10', dct)
    assert result is True

def test_match_one_greater_than_number():
    dct = {'key': 15}
    result = _match_one('key>10', dct)
    assert result is True

def test_match_one_not_equal_number():
    dct = {'key': 10}
    result = _match_one('key!=10', dct)
    assert result is False

def test_match_one_equals_string():
    dct = {'key': 'abc'}
    result = _match_one('key=abc', dct)
    assert result is True

def test_match_one_unary_operator_empty_key():
    dct = {}
    result = _match_one('key', dct)
    assert result is False  # because key is not present, and operator is empty, which is v is not None, but None is False

def test_match_one_unary_not_key_present():
    dct = {'key': 'value'}
    result = _match_one('!key', dct)
    assert result is False  # !key is checking if key is None, but it's present, so returns False


def test_match_one_operator_with_strval_and_intval():
    dct = {'key': 'test'}
    result = _match_one('key=string', dct)
    assert result is False  # 'test' != 'string' is False

def test_match_one_operator_with_strval_and_intval_and_string_value():
    dct = {'key': '123'}
    result = _match_one('key=123', dct)
    assert result is True  # '123' == '123' is True

def test_match_one_operator_with_strval_and_intval_and_number_value():
    dct = {'key': 123}
    result = _match_one('key=string', dct)
    assert result is False  # op is '=', actual is number, comparison is string, but code checks if op is = or !=, and since actual is number, it's allowed, but comparison is string, so '123' == 'string' is False

def test_match_one_operator_with_strval_and_intval_and_number_value_and_op_eq():
    dct = {'key': 10}
    result = _match_one('key=10', dct)
    assert result is True

def test_match_one_operator_with_strval_and_intval_and_number_value_and_op_ne():
    dct = {'key': 10}
    result = _match_one('key!=10', dct)
    assert result is False

def test_match_one_operator_with_strval_and_intval_and_string_value_and_op_ne():
    dct = {'key': '10'}
    result = _match_one('key!=10', dct)
    assert result is False  # '10' != '10' is False, but code may have different logic


