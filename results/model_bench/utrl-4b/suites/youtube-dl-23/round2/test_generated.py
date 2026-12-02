import re
import pytest
from youtube_dl.utils import js_to_json

def test_js_to_json_true():
    assert js_to_json('true') == 'true'

def test_js_to_json_false():
    assert js_to_json('false') == 'false'

def test_js_to_json_null():
    assert js_to_json('null') == 'null'

def test_js_to_json_comment():
    assert js_to_json('// comment') == ''

def test_js_to_json_block_comment():
    assert js_to_json('/* comment */') == ''

def test_js_to_json_string_with_quotes():
    # Input: "hello"
    result = js_to_json('"hello"')
    assert result == '"hello"'

def test_js_to_json_string_with_single_quotes():
    # Input: 'hello'
    result = js_to_json("'hello'")
    assert result == '"hello"'

def test_js_to_json_string_with_escape():
    # Input: "hello\\n"
    result = js_to_json('"hello\\n"')
    assert result == '"hello\\n"'


def test_js_to_json_number_decimal():
    assert js_to_json('123') == '123'



def test_js_to_json_number_hex():
    assert js_to_json('0x1a') == '26'
