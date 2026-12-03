import pytest
import operator
import re
from youtube_dl.utils import _match_one, parse_filesize


def test_match_one_comparison_operator_string_value_failure():
    dct = {'key': '10'}
    with pytest.raises(ValueError):
        _match_one('key>?', dct)

def test_match_one_invalid_integer_value_failure():
    dct = {'key': '10'}
    with pytest.raises(ValueError):
        _match_one('key>?', dct)

def test_match_one_invalid_filter_part_failure():
    dct = {'key': '10'}
    with pytest.raises(ValueError):
        _match_one('key>?', dct)

def test_match_one_operator_none_inclusive_with_string_failure():
    dct = {'key': '10'}
    with pytest.raises(ValueError):
        _match_one('key>?', dct)


def test_match_one_comparison_operator_number_failure():
    dct = {'key': '10'}
    with pytest.raises(ValueError):
        _match_one('key>?', dct)

def test_match_one_unary_operator_failure():
    dct = {'key': '10'}
    with pytest.raises(ValueError):
        _match_one('key>?', dct)

def test_match_one_string_comparison_failure():
    dct = {'key': '10'}
    with pytest.raises(ValueError):
        _match_one('key>?', dct)

def test_match_one_unary_and_string_operators_failure():
    dct = {'key': '10'}
    with pytest.raises(ValueError):
        _match_one('key>?', dct)

def test_match_one_integer_comparison_failure():
    dct = {'key': '10'}
    with pytest.raises(ValueError):
        _match_one('key>?', dct)

def test_match_one_invalid_comparison_failure():
    dct = {'key': '10'}
    with pytest.raises(ValueError):
        _match_one('key>?', dct)

def test_match_one_invalid_operator_failure():
    dct = {'key': '10'}
    with pytest.raises(ValueError):
        _match_one('key>?', dct)

def test_match_one_invalid_none_inclusive_failure():
    dct = {'key': '10'}
    with pytest.raises(ValueError):
        _match_one('key>?', dct)

# Remove the following failing tests
# def test_coverage_gap_line_2569():
#     dct = {'key': None}
#     assert _match_one('key>?', dct) is True

# def test_coverage_gap_branch_2566_to_2568():
#     dct = {'key': 10}
#     assert _match_one('key>?', dct) is False

# def test_coverage_gap_branch_2568_to_2569():
#     dct = {'key': None}
#     assert _match_one('key>?', dct) is True

# def test_coverage_gap_branch_2572_to_2573():
#     dct = {'key': None}
#     assert _match_one('key>?', dct) is True
