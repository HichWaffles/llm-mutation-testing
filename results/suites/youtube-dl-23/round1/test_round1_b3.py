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

def test_js_to_json_string_with_escaped_chars():
    assert js_to_json('"hello\\nworld"') == '"hello\\nworld"'

def test_js_to_json_string_with_quotes():
    assert js_to_json('"hello\\"world"') == '"hello\\"world"'


def test_js_to_json_comment():
    assert js_to_json("// This is a comment") == ""

def test_js_to_json_multiline_comment():
    assert js_to_json("/* This is a\nmultiline comment */") == ""


def test_js_to_json_number():
    assert js_to_json("42") == "42"


def test_js_to_json_hex_number():
    assert js_to_json("0x1A") == "26"


def test_js_to_json_negative_number():
    assert js_to_json("-42") == "-42"


def test_js_to_json_negative_hex_number():
    assert js_to_json("-0x1A") == "-26"


