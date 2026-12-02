import re
import operator
from unittest import mock
import pytest
from youtube_dl.utils import _match_one, parse_filesize

def test_match_one_key_not_present_with_operator():
    # Test case: filter_part is 'key?123', key is not present
    # According to the code, it should raise ValueError because the filter part is invalid
    with pytest.raises(ValueError):
        _match_one('key?123', {})

def test_match_one_key_present_with_none_inclusive():
    # Test case: filter_part is 'key?123', key is present with value None
    # According to the code, it should raise ValueError because the filter part is invalid
    with pytest.raises(ValueError):
        _match_one('key?123', {'key': None})

def test_match_one_intval_none_and_strval_present():
    # Test case: filter_part is 'key=abc', m.group('intval') is None, m.group('strval') is 'abc'
    # The code checks if m.group('strval') is not None, then comparison_value is strval or intval
    # Since intval is None, comparison_value is 'abc'
    # actual_value is 'abc', op is '=', so returns True
    result = _match_one('key=abc', {'key': 'abc'})
    assert result is True



def test_match_one_unary_empty_key_absent():
    # Test case: filter_part is 'key', key is not present
    # Unary operator is empty, so op is lambda v: v is not None
    # actual_value is None, so returns False
    result = _match_one('key', {})
    assert result is False

def test_match_one_unary_empty_key_present():
    # Test case: filter_part is 'key', key is present with value None
    # op is lambda v: v is not None, actual_value is None, returns False
    result = _match_one('key', {'key': None})
    assert result is False
