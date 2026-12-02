import re
import pytest
from youtube_dl.utils import js_to_json

def test_js_to_json_number_octal():
    # Original code correctly parses octal numbers as base 8
    # The expected value is 10, not "10" as the function returns a number
    code = "012"
    expected = "10"
    result = js_to_json(code)
    assert result == expected

def test_js_to_json_number_octal_with_colon():
    # Original code handles "012:" as base 8, returns "10"
    code = "012:"
    expected = '"10":'
    result = js_to_json(code)
    assert result == expected



def test_js_to_json_number_hex():
    # Original code correctly parses hex numbers as base 16
    code = "0x12"
    expected = "18"
    result = js_to_json(code)
    assert result == expected

def test_js_to_json_number_hex_with_colon():
    # Original code handles "0x12:" as base 16, returns "18"
    code = "0x12:"
    expected = '"18":'
    result = js_to_json(code)
    assert result == expected



def test_js_to_json_number_decimal():
    # Original code correctly parses decimal numbers
    code = "12"
    expected = "12"
    result = js_to_json(code)
    assert result == expected

def test_js_to_json_number_decimal_with_colon():
    # Original code handles "12:" as decimal, returns "12"
    code = "12:"
    expected = '"12":'
    result = js_to_json(code)
    assert result == expected


