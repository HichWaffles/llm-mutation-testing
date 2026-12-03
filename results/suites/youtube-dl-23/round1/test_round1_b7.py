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

def test_js_to_json_number():
    assert js_to_json("123") == "123"


def test_js_to_json_hex_number():
    assert js_to_json("0x1A") == "26"

def test_js_to_json_octal_number():
    assert js_to_json("012") == "10"

def test_js_to_json_comment():
    assert js_to_json("// comment") == ""

def test_js_to_json_multiline_comment():
    assert js_to_json("/* comment */") == ""



@given(st.text())
def test_js_to_json_hypothetical(input_text):
    result = js_to_json(input_text)
    assert isinstance(result, str)
