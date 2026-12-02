import re
import pytest
from youtube_dl.utils import js_to_json

def test_js_to_json_number_hex_with_colon():
    # Original code converts "0x12:" to "18:"
    input_code = "0x12:"
    expected_output = '"18":'
    result = js_to_json(input_code)
    assert result == expected_output

def test_js_to_json_number_hex_without_colon():
    # Original code converts "0x12" to "18"
    input_code = "0x12"
    expected_output = '18'
    result = js_to_json(input_code)
    assert result == expected_output

def test_js_to_json_number_decimal_with_colon():
    # Original code converts "12:" to "12:"
    input_code = "12:"
    expected_output = '"12":'
    result = js_to_json(input_code)
    assert result == expected_output

def test_js_to_json_number_decimal_without_colon():
    # Original code converts "12" to "12"
    input_code = "12"
    expected_output = '12'
    result = js_to_json(input_code)
    assert result == expected_output

def test_js_to_json_true():
    input_code = "true"
    expected_output = "true"
    result = js_to_json(input_code)
    assert result == expected_output

def test_js_to_json_false():
    input_code = "false"
    expected_output = "false"
    result = js_to_json(input_code)
    assert result == expected_output

def test_js_to_json_null():
    input_code = "null"
    expected_output = "null"
    result = js_to_json(input_code)
    assert result == expected_output

def test_js_to_json_comment():
    input_code = "/* comment */"
    expected_output = ""
    result = js_to_json(input_code)
    assert result == expected_output

def test_js_to_json_block_comment():
    input_code = "/* block comment */"
    expected_output = ""
    result = js_to_json(input_code)
    assert result == expected_output

def test_js_to_json_string_with_quotes():
    input_code = "\"key\": \"value\""
    expected_output = '"key": "value"'
    result = js_to_json(input_code)
    assert result == expected_output



def test_js_to_json_number_decimal():
    input_code = "42"
    expected_output = '42'
    result = js_to_json(input_code)
    assert result == expected_output

def test_js_to_json_number_hex_with_colon_and_escape():
    input_code = "0x12:3"
    expected_output = '"18":3'
    result = js_to_json(input_code)
    assert result == expected_output



