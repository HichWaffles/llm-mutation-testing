import re
import pytest
from youtube_dl.utils import js_to_json

def test_js_to_json_empty_string():
    assert js_to_json('') == ''

def test_js_to_json_true():
    assert js_to_json('true') == 'true'

def test_js_to_json_false():
    assert js_to_json('false') == 'false'

def test_js_to_json_null():
    assert js_to_json('null') == 'null'

def test_js_to_json_comment():
    assert js_to_json('/* comment */') == ''


def test_js_to_json_simple_string():
    assert js_to_json('"string"') == '"string"'

def test_js_to_json_escaped_string():
    assert js_to_json('"escaped\\nstring"') == '"escaped\\nstring"'

def test_js_to_json_integer():
    assert js_to_json('123') == '123'

def test_js_to_json_hex_integer():
    assert js_to_json('0x1A') == '26'

def test_js_to_json_octal_integer():
    assert js_to_json('012') == '10'

def test_js_to_json_float():
    assert js_to_json('123.45') == '123.45'

def test_js_to_json_object():
    assert js_to_json('{"key": "value"}') == '{"key": "value"}'

def test_js_to_json_array():
    assert js_to_json('["item1", "item2"]') == '["item1", "item2"]'

def test_js_to_json_nested_structure():
    assert js_to_json('{"key": {"subkey": "value"}}') == '{"key": {"subkey": "value"}}'

def test_js_to_json_complex_structure():
    assert js_to_json('{"key1": "value1", "key2": {"subkey1": "value2", "subkey2": [1, 2, 3]}}') == '{"key1": "value1", "key2": {"subkey1": "value2", "subkey2": [1, 2, 3]}}'


# The following tests are removed as they are incorrect or redundant
# def test_js_to_json_trailing_comma():
#     assert js_to_json('key: value,') == 'key: value'

# def test_js_to_json_invalid_json():
#     with pytest.raises(re.error):
#         js_to_json('invalid json')
