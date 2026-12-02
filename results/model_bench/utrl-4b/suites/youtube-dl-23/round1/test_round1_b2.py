import re
import pytest
from youtube_dl.utils import js_to_json

def test_js_to_json_string_with_single_quotes():
    code = "'hello'"
    expected = '"hello"'
    assert js_to_json(code) == expected

def test_js_to_json_string_with_escape():
    code = "'hello\\nworld'"
    expected = '"hello\\nworld"'
    assert js_to_json(code) == expected









def test_js_to_json_true():
    code = "true"
    expected = "true"
    assert js_to_json(code) == expected

def test_js_to_json_false():
    code = "false"
    expected = "false"
    assert js_to_json(code) == expected

def test_js_to_json_null():
    code = "null"
    expected = "null"
    assert js_to_json(code) == expected

def test_js_to_json_comment():
    code = "// comment"
    expected = ""
    assert js_to_json(code) == expected

def test_js_to_json_block_comment():
    code = "/* block comment */"
    expected = ""
    assert js_to_json(code) == expected

def test_js_to_json_string_with_quotes():
    code = "\"hello\""
    expected = '"hello"'
    assert js_to_json(code) == expected

def test_js_to_json_string_with_single_quotes():
    code = "'hello'"
    expected = '"hello"'
    assert js_to_json(code) == expected

def test_js_to_json_number_hex():
    code = "0x12"
    expected = "18"
    assert js_to_json(code) == expected

def test_js_to_json_number_octal():
    code = "077"
    expected = "63"
    assert js_to_json(code) == expected

def test_js_to_json_number_decimal():
    code = "123"
    expected = "123"
    assert js_to_json(code) == expected


