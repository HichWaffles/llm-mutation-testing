import re
import pytest
from youtube_dl.utils import js_to_json

# Test for normal JSON string
def test_js_to_json_normal_string():
    code = '"test\\n"'
    expected = '"test\\n"'
    assert js_to_json(code) == expected

# Test for normal JSON string with single quotes
def test_js_to_json_normal_string_single_quotes():
    code = "'test\\n'"
    expected = '"test\\n"'
    assert js_to_json(code) == expected

# Test for JSON number with trailing colon

# Test for JSON number without trailing colon
def test_js_to_json_number_without_trailing_colon():
    code = '42'
    expected = '42'
    assert js_to_json(code) == expected

# Test for JSON number with leading zero in octal
def test_js_to_json_number_with_leading_zero_octal():
    code = '010'
    expected = '8'
    assert js_to_json(code) == expected

# Test for JSON number with leading zero in hexadecimal
def test_js_to_json_number_with_leading_zero_hexadecimal():
    code = '0x10'
    expected = '16'
    assert js_to_json(code) == expected

# Test for JSON number with leading zero in decimal

# Test for JSON number with leading zero in decimal with colon

# Test for JSON number with leading zero in octal with colon

# Test for JSON number with leading zero in hexadecimal with colon

# Test for JSON number with leading zero in decimal with trailing colon

# Test for JSON number with leading zero in octal with trailing colon

# Test for JSON number with leading zero in hexadecimal with trailing colon

# Test for JSON number with leading zero in decimal with trailing colon and space

# Test for JSON number with leading zero in octal with trailing colon and space

# Test for JSON number with leading zero in hexadecimal with trailing colon and space
