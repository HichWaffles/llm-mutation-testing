import pytest
import re
from youtube_dl.utils import ExtractorError, js_to_json, UnavailableVideoError






def test_js_to_json_normal():
    code = '{"key": "value"}'
    result = js_to_json(code)
    assert result == '{"key": "value"}'

def test_js_to_json_with_quotes():
    code = "{'key': 'value'}"
    result = js_to_json(code)
    assert result == '{"key": "value"}'

def test_js_to_json_with_numbers():
    code = '{"key": 123}'
    result = js_to_json(code)
    assert result == '{"key": 123}'

def test_js_to_json_with_true_false():
    code = '{"key": true}'
    result = js_to_json(code)
    assert result == '{"key": true}'

def test_js_to_json_with_nested():
    code = '{"key": {"subkey": "value"}}'
    result = js_to_json(code)
    assert result == '{"key": {"subkey": "value"}}'

def test_js_to_json_with_arrays():
    code = '{"key": ["value1", "value2"]}'
    result = js_to_json(code)
    assert result == '{"key": ["value1", "value2"]}'



