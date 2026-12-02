import pytest
from youtube_dl.utils import js_to_json




def test_js_number_hex():
    code = '0x123'
    result = js_to_json(code)
    assert result == '291'

def test_js_number_hex_with_colon():
    code = '0x123:'
    result = js_to_json(code)
    assert result == '"291":'

def test_js_number_octal():
    code = '0123'
    result = js_to_json(code)
    assert result == '83'

def test_js_number_octal_with_colon():
    code = '0123:'
    result = js_to_json(code)
    assert result == '"83":'



def test_js_string_with_escape_newline():
    code = '"This is a \\n string"'
    result = js_to_json(code)
    assert result == '"This is a \\n string"'

def test_js_string_with_escape_backslash():
    code = '"This is a \\\\ string"'
    result = js_to_json(code)
    assert result == '"This is a \\\\ string"'


def test_js_string_with_escape_backtick():
    code = '"This is a `string`"'
    result = js_to_json(code)
    assert result == '"This is a `string`"'

def test_js_string_with_escape_carriage_return():
    code = '"This is a \\r string"'
    result = js_to_json(code)
    assert result == '"This is a \\r string"'

def test_js_string_with_escape_tab():
    code = '"This is a \\t string"'
    result = js_to_json(code)
    assert result == '"This is a \\t string"'

def test_js_string_with_escape_f():
    code = '"This is a \\f string"'
    result = js_to_json(code)
    assert result == '"This is a \\f string"'

def test_js_string_with_escape_n():
    code = '"This is a \\n string"'
    result = js_to_json(code)
    assert result == '"This is a \\n string"'

def test_js_string_with_escape_b():
    code = '"This is a \\b string"'
    result = js_to_json(code)
    assert result == '"This is a \\b string"'




def test_js_string_with_escape_u():
    code = '"This is a \\u string"'
    result = js_to_json(code)
    assert result == '"This is a \\u string"'

def test_js_string_with_escape_u00():
    code = '"This is a \\u00 string"'
    result = js_to_json(code)
    assert result == '"This is a \\u00 string"'

def test_js_string_with_escape_u000():
    code = '"This is a \\u000 string"'
    result = js_to_json(code)
    assert result == '"This is a \\u000 string"'

def test_js_string_with_escape_u0000():
    code = '"This is a \\u0000 string"'
    result = js_to_json(code)
