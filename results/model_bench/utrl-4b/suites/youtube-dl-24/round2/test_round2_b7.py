import re
import operator
from unittest import mock
import pytest
from youtube_dl.utils import _match_one, parse_filesize

def test_match_one_equals_number():
    dct = {'key': 10}
    result = _match_one("key=10", dct)
    assert result is True

def test_match_one_less_than_number():
    dct = {'key': 5}
    result = _match_one("key<10", dct)
    assert result is True

def test_match_one_greater_than_number():
    dct = {'key': 5}
    result = _match_one("key>10", dct)
    assert result is False

def test_match_one_not_equal_number():
    dct = {'key': 5}
    result = _match_one("key!=10", dct)
    assert result is True

def test_match_one_equals_string():
    dct = {'key': 'abc'}
    result = _match_one("key=abc", dct)
    assert result is True

def test_match_one_unary_operator_empty_key_present():
    dct = {'key': 42}
    result = _match_one("key", dct)
    assert result is True

def test_match_one_unary_operator_not_key_present():
    dct = {}
    result = _match_one("!key", dct)
    assert result is True


def test_match_one_unary_operator_not_key_with_number_value():
    dct = {'key': 42}
    result = _match_one("!key", dct)
    assert result is False

def test_match_one_unary_operator_not_key_with_string_value():
    dct = {'key': 'abc'}
    result = _match_one("!key", dct)
    assert result is False





def test_match_one_equal_string_value():
    dct = {'key': 'a'}
    result = _match_one("key=a", dct)
    assert result is True

def test_match_one_not_equal_string_value():
    dct = {'key': 'a'}
    result = _match_one("key!=a", dct)
    assert result is False

def test_match_one_operator_with_strval_and_intval():
    dct = {'key': 10}
    result = _match_one("key=10", dct)
    assert result is True


def test_match_one_operator_with_strval_and_intval_and_number_value():
    dct = {'key': 10}
    result = _match_one("key=10", dct)
    assert result is True

def test_match_one_operator_with_strval_and_intval_and_number_value_and_op_eq():
    dct = {'key': 10}
    result = _match_one("key=10", dct)
    assert result is True

def test_match_one_operator_with_strval_and_intval_and_number_value_and_op_ne():
    dct = {'key': 10}
    result = _match_one("key!=10", dct)
    assert result is False




def test_match_one_unary_operator_empty_key_with_value_present():
    dct = {'key': 42}
    result = _match_one("key", dct)
    assert result is True

def test_match_one_with_strval_and_intval_and_op_lt():
    dct = {'key': 5}
    result = _match_one("key<10", dct)
    assert result is True

def test_match_one_with_strval_and_intval_and_op_gt():
    dct = {'key': 5}
    result = _match_one("key>10", dct)
    assert result is False

def test_match_one_with_strval_and_intval_and_op_eq():
    dct = {'key': 5}
    result = _match_one("key=5", dct)
    assert result is True

def test_match_one_with_strval_and_intval_and_op_ne():
    dct = {'key': 5}
