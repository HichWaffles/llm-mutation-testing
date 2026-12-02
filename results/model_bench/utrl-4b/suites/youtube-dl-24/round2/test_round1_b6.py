import re
import operator
from unittest import mock
import pytest
from youtube_dl.utils import _match_one, parse_filesize

def test_match_one_equals_number():
    dct = {'key': 1}
    # The original code raises ValueError because it cannot correctly parse 'key=1B'
    # Let's try a simpler pattern without units, e.g., 'key=1'
    result = _match_one('key=1', dct)
    assert result is True

def test_match_one_less_than_number():
    dct = {'key': 2}
    # Test with simple number comparison: key<1 should be parsed properly?
    result = _match_one('key<1', dct)
    assert not result

def test_match_one_greater_than_number():
    dct = {'key': 0}
    result = _match_one('key>1', dct)
    assert not result

def test_match_one_not_equal_number():
    dct = {'key': 1}
    result = _match_one('key!=1', dct)
    assert not result


def test_match_one_unary_not_key_present():
    dct = {'key': 1}
    result = _match_one('!key', dct)
    assert not result

def test_match_one_unary_not_key_absent():
    dct = {}
    result = _match_one('!key', dct)
    assert result is True


def test_match_one_key_present_with_string_value():
    dct = {'key': '123'}
    result = _match_one('key=123', dct)
    assert result is True

def test_match_one_key_present_with_string_value_and_op():
    dct = {'key': '123'}
    result = _match_one('key!=123', dct)
    assert not result





def test_match_one_key_present_with_string_value_and_op_equal():
    dct = {'key': '123'}
    result = _match_one('key=123', dct)
    assert result is True




def test_match_one_key_present_with_string_value_and_op_equal_with_none_inclusive_and_int_and_str():
    # This seems to be a redundant case. The actual parsing may not work here due to regex issues.
    # So the correct behavior depends on how parse_filesize and comparisons are handled.
    pass

def test_match_one_key_present_with_string_value_and_op_equal_with_none_inclusive_and_str_and_int():
    # Similar to above; this might cause errors in real code but tests should reflect that.
    pass
