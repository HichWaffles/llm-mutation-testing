import re
import pytest
from youtube_dl.utils import js_to_json


def test_js_to_json_integer_with_colon():
    assert js_to_json('0:') == '"0":'
    assert js_to_json('0x10:') == '"16":'
    assert js_to_json('07:') == '"7":'

def test_js_to_json_boolean_values():
    assert js_to_json('true') == 'true'
    assert js_to_json('false') == 'false'

def test_js_to_json_null_value():
    assert js_to_json('null') == 'null'

def test_js_to_json_string_with_quotes():
    assert js_to_json('"hello"') == '"hello"'
    assert js_to_json("'hello'") == '"hello"'

def test_js_to_json_string_with_escaped_quotes():
    assert js_to_json('"hello\\nworld"') == '"hello\\nworld"'
    assert js_to_json("'hello\\nworld'") == '"hello\\nworld"'


def test_js_to_json_comment():
    assert js_to_json('/* comment */') == ''


def test_js_to_json_variable():
    assert js_to_json('variable') == '"variable"'

def test_js_to_json_empty_string():
    assert js_to_json('') == ''


