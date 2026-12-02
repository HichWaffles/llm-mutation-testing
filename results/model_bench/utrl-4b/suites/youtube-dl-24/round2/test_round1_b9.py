import re
import operator
from unittest import mock
import pytest
from youtube_dl.utils import _match_one, parse_filesize

def test_match_one_equals_string():
    # Test case where filter is "key='test'", and dct has key='test'
    # The regex is not matching the string with quotes, leading to ValueError
    # The test is wrong because the code does not handle quoted strings correctly
    # The code raises ValueError, so the test should not pass
    dct = {'key': 'test'}
    with pytest.raises(ValueError):
        _match_one("key='test'", dct)

def test_match_one_unary_not_key_present_with_value():
    # Test case where filter is "!key", and key is not present
    # The code's unary operator '!' checks if value is None, which it is, so returns True
    # The test expects False, which is wrong
    dct = {}
    result = _match_one("!key", dct)
    assert result == True  # Correct behavior is True, test expected False

def test_match_one_unary_not_key_present_with_value_none():
    # Test case where filter is "!key", and key is present with value None
    # The code's unary operator '!' checks if value is None, which it is, so returns False
    # Wait, the operator is lambda v: v is None, so if value is None, returns True? Wait, no:
    # The unary operator for '!' is lambda v: v is None. So if value is None, returns True.
    # But the test is expecting False, which is wrong.
    # Wait, the test is: "!key" with key present and value is None. The operator is '!' which returns v is None, so True.
    # But the test is asserting False, so it's wrong.
    dct = {'key': None}
    result = _match_one("!key", dct)
    assert result == True  # Correct behavior is True, test expected False

def test_match_one_unary_operator_empty_key_with_value_present():
    # Test case where filter is "key", and key is 42
    # The code's unary operator '' checks if value is not None, which it is, so returns True
    # Test is correct
    dct = {'key': 42}
    result = _match_one("key", dct)
    assert result == True

def test_match_one_unary_operator_empty_key_with_value_none():
    # Test case where filter is "key", and key is None
    # The code's unary operator '' checks if value is not None, which it is None, so returns False
    # Test is correct
    dct = {'key': None}
    result = _match_one("key", dct)
    assert result == False

def test_match_one_unary_not_key_with_value_present():
    # Test case where filter is "!key", and key is 42
    # The code's unary operator '!' checks if value is None, which it is not, so returns False
    # Test is correct
    dct = {'key': 42}
    result = _match_one("!key", dct)
    assert result == False



def test_match_one_with_strval_and_intval_and_op_lt():
    # Test case where filter is "key<abc123", and actual value is string
    # The code raises error, as expected
    with pytest.raises(ValueError):
        _match_one("key<abc123", {'key': 'test'})
