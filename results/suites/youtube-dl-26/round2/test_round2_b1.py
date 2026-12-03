import re
import pytest
from youtube_dl.utils import js_to_json

# Test for normal string with escape sequences

# Test for normal string with escape sequences

# Test for comment
def test_js_to_json_comment():
    code = '/* comment */'
    expected = ''
    assert js_to_json(code) == expected

# Test for comment with trailing comma

# Test for integer with base 16
def test_js_to_json_integer_base_16():
    code = '0x10'
    expected = '16'
    assert js_to_json(code) == expected

# Test for integer with base 8
def test_js_to_json_integer_base_8():
    code = '010'
    expected = '8'
    assert js_to_json(code) == expected

# Test for integer with trailing colon
def test_js_to_json_integer_with_trailing_colon():
    code = '0x10:'
    expected = '"16":'
    assert js_to_json(code) == expected

# Test for integer without trailing colon
def test_js_to_json_integer_without_trailing_colon():
    code = '0x10'
    expected = '16'
    assert js_to_json(code) == expected

# Test for integer with leading zero
def test_js_to_json_integer_with_leading_zero():
    code = '010'
    expected = '8'
    assert js_to_json(code) == expected

# Test for integer with leading zero and trailing colon
def test_js_to_json_integer_with_leading_zero_and_trailing_colon():
    code = '010:'
    expected = '"8":'
    assert js_to_json(code) == expected

# Test for integer with leading zero and trailing colon
def test_js_to_json_integer_with_leading_zero_and_trailing_colon_2():
    code = '010:'
    expected = '"8":'
    assert js_to_json(code) == expected

# Test for integer with leading zero and trailing colon
def test_js_to_json_integer_with_leading_zero_and_trailing_colon_3():
    code = '010:'
    expected = '"8":'
    assert js_to_json(code) == expected

# Test for integer with leading zero and trailing colon
def test_js_to_json_integer_with_leading_zero_and_trailing_colon_4():
    code = '010:'
    expected = '"8":'
    assert js_to_json(code) == expected

# Test for integer with leading zero and trailing colon
def test_js_to_json_integer_with_leading_zero_and_trailing_colon_5():
    code = '010:'
    expected = '"8":'
    assert js_to_json(code) == expected

# Test for integer with leading zero and trailing colon
def test_js_to_json_integer_with_leading_zero_and_trailing_colon_6():
    code = '010:'
    expected = '"8":'
    assert js_to_json(code) == expected

# Test for integer with leading zero and trailing colon
def test_js_to_json_integer_with_leading_zero_and_trailing_colon_7():
    code = '010:'
    expected = '"8":'
    assert js_to_json(code) == expected

# Test for integer with leading zero and trailing colon
