import re
import pytest
from youtube_dl.utils import js_to_json
from hypothesis import given, strategies as st

def test_js_to_json_empty():
    assert js_to_json("") == ""

def test_js_to_json_true():
    assert js_to_json("true") == "true"

def test_js_to_json_false():
    assert js_to_json("false") == "false"

def test_js_to_json_null():
    assert js_to_json("null") == "null"

def test_js_to_json_string():
    assert js_to_json('"hello"') == '"hello"'

def test_js_to_json_string_with_quotes():
    assert js_to_json('"hello\\nworld"') == '"hello\\nworld"'

def test_js_to_json_string_with_backslash():
    assert js_to_json('"hello\\\"world"') == '"hello\\\"world"'


def test_js_to_json_string_with_newline():
    assert js_to_json('"hello\\nworld"') == '"hello\\nworld"'

def test_js_to_json_string_with_carriage_return():
    assert js_to_json('"hello\\rworld"') == '"hello\\rworld"'

def test_js_to_json_string_with_tab():
    assert js_to_json('"hello\\tworld"') == '"hello\\tworld"'

def test_js_to_json_string_with_formfeed():
    assert js_to_json('"hello\\fworld"') == '"hello\\fworld"'

def test_js_to_json_string_with_backspace():
    assert js_to_json('"hello\\bworld"') == '"hello\\bworld"'

def test_js_to_json_string_with_unicode():
    assert js_to_json('"hello\\u0048world"') == '"hello\\u0048world"'















def test_js_to_json_string_with_leading_and_trailing_unicode():
    assert js_to_json('\u0022hello\u0022') == '"hello"'

def test_js_to_json_string_with_leading_and_trailing_hex():
    assert js_to_json('\x22hello\x22') == '"hello"'










