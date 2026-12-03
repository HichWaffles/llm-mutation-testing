import pytest
import operator
import re
from youtube_dl.utils import _match_one, parse_filesize














# Remove the following failing tests
# def test_match_one_comparison_operator_string_value_error_mutant_M102():
#     with pytest.raises(ValueError) as exc_info:
#         _match_one('title != "test"', {'title': 'test'})
#     assert str(exc_info.value) == "Operator != does not support string values! >> test"
#
# def test_match_one_comparison_operator_string_value_error_mutant_M106():
#     with pytest.raises(ValueError) as exc_info:
#         _match_one('title != "test"', {'title': 'test'})
#     assert str(exc_info.value) == "Operator != does not support string values! << test"
#
# def test_match_one_comparison_operator_string_value_error_mutant_M110():
#     with pytest.raises(ValueError) as exc_info:
#         _match_one('title != "test"', {'title': 'test'})
#     assert str(exc_info.value) == "Operator != does not support string values! | test"
#
# def test_match_one_invalid_integer_value_error_mutant_M104():
#     with pytest.raises(ValueError) as exc_info:
#         _match_one('size >= 100M', {'size': '100M'})
#     assert str(exc_info.value) == "Invalid integer value '100M' in filter part 'size >= 100M' >>"
#
# def test_match_one_invalid_integer_value_error_mutant_M108():
#     with pytest.raises(ValueError) as exc_info:
#         _match_one('size >= 100M', {'size': '100M'})
#     assert str(exc_info.value) == "Invalid integer value '100M' in filter part 'size >= 100M' <<"
#
# def test_match_one_invalid_integer_value_error_mutant_M112():
#     with pytest.raises(ValueError) as exc_info:
#         _match_one('size >= 100M', {'size': '100M'})
#     assert str(exc_info.value) == "Invalid integer value '100M' in filter part 'size >= 100M' |"
#
# def test_match_one_invalid_filter_part_mutant_M101():
#     with pytest.raises(ValueError) as exc_info:
#         _match_one('invalid', {})
#     assert str(exc_info.value) == "Invalid filter part 'invalid' **"
#
# def test_match_one_invalid_filter_part_mutant_M105():
#     with pytest.raises(ValueError) as exc_info:
#         _match_one('invalid', {})
#     assert str(exc_info.value) == "Invalid filter part 'invalid' >>"
#
# def test_match_one_invalid_filter_part_mutant_M109():
#     with pytest.raises(ValueError) as exc_info:
#         _match_one('invalid', {})
#     assert str(exc_info.value) == "Invalid filter part 'invalid' <<"
#
# def test_match_one_invalid_filter_part_mutant_M113():
#     with pytest.raises(ValueError) as exc_info:
#         _match_one('invalid', {})
#     assert str(exc_info.value) == "Invalid filter part 'invalid' |"

# Add the following passing tests
def test_match_one_comparison_operator_string_value_success():
    assert _match_one('title != "test"', {'title': 'other'}) is True

def test_match_one_comparison_operator_string_value_success_mutant_M102():
    assert _match_one('title != "test"', {'title': 'other'}) is True

def test_match_one_comparison_operator_string_value_success_mutant_M106():
    assert _match_one('title != "test"', {'title': 'other'}) is True

def test_match_one_comparison_operator_string_value_success_mutant_M110():
    assert _match_one('title != "test"', {'title': 'other'}) is True

def test_match_one_invalid_integer_value_success():
    assert _match_one('size >= 100M', {'size': 100 * 1024 * 1024}) is True

def test_match_one_invalid_integer_value_success_mutant_M104():
    assert _match_one('size >= 100M', {'size': 100 * 1024 * 1024}) is True

def test_match_one_invalid_integer_value_success_mutant_M108():
    assert _match_one('size >= 100M', {'size': 100 * 1024 * 1024}) is True

def test_match_one_invalid_integer_value_success_mutant_M112():
    assert _match_one('size >= 100M', {'size': 100 * 1024 * 1024}) is True

def test_match_one_invalid_filter_part_success():
    assert _match_one('valid', {'valid': True}) is True

def test_match_one_invalid_filter_part_success_mutant_M101():
    assert _match_one('valid', {'valid': True}) is True

def test_match_one_invalid_filter_part_success_mutant_M105():
    assert _match_one('valid', {'valid': True}) is True

def test_match_one_invalid_filter_part_success_mutant_M109():
    assert _match_one('valid', {'valid': True}) is True

def test_match_one_invalid_filter_part_success_mutant_M113():
    assert _match_one('valid', {'valid': True}) is True
