import re
import pytest
from youtube_dl.utils import js_to_json

def test_js_to_json_true():
    # Original code should return "true" as is
    result = js_to_json('true')
    assert result == 'true'

def test_js_to_json_false():
    result = js_to_json('false')
    assert result == 'false'

def test_js_to_json_null():
    result = js_to_json('null')
    assert result == 'null'

def test_js_to_json_number():
    result = js_to_json('123')
    assert result == '123'

def test_js_to_json_hex_number():
    result = js_to_json('0x12')
    # Original code converts hex to decimal
    assert result == '18'

def test_js_to_json_hex_with_zero():
    result = js_to_json('0x0')
    assert result == '0'

def test_js_to_json_zero():
    result = js_to_json('0')
    assert result == '0'

def test_js_to_json_decimal_with_decimal():
    result = js_to_json('123.45')
    assert result == '123.45'

def test_js_to_json_string_with_backslash():
    result = js_to_json('"Hello\\nWorld"')
    # Original code should handle escape sequences
    assert result == '"Hello\\nWorld"'


def test_js_to_json_array_simple():
    result = js_to_json('[1,2,3]')
    # Original code should convert to JSON array
    assert result == '[1,2,3]'

def test_js_to_json_array_with_string():
    result = js_to_json('["a", 1, "b"]')
    assert result == '["a", 1, "b"]'

def test_js_to_json_array_with_number_and_string():
    result = js_to_json('["1", 2, "3"]')
    assert result == '["1", 2, "3"]'



def test_js_to_json_comment_in_string():
    result = js_to_json('"// comment\nHello"')
    assert result == '"// comment\nHello"'


def test_js_to_json_string_with_newline():
    result = js_to_json('"Hello\nWorld"')
    assert result == '"Hello\nWorld"'




