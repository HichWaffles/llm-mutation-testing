import pytest
import re
from youtube_dl.utils import ExtractorError, js_to_json, UnavailableVideoError

def test_extractor_error_init_with_cause():
    cause = Exception("Original error")
    error = ExtractorError("Test message", cause=cause)
    assert error.cause == cause



def test_extractor_error_init_with_traceback():
    tb = "Traceback object"
    error = ExtractorError("Test message", tb=tb)
    assert error.traceback == tb

def test_js_to_json_fix_kv():
    code = '{"key": "value"}'
    result = js_to_json(code)
    assert result == '{"key": "value"}'

def test_js_to_json_fix_kv_with_single_quoted_key():
    code = "{'key': 'value'}"
    result = js_to_json(code)
    assert result == '{"key": "value"}'

def test_js_to_json_fix_kv_with_double_quoted_key():
    code = '{"key": "value"}'
    result = js_to_json(code)
    assert result == '{"key": "value"}'










def test_js_to_json_fix_kv_with_empty_object():
    code = "{}"
    result = js_to_json(code)
    assert result == "{}"

def test_js_to_json_fix_kv_with_empty_array():
    code = "[]"
    result = js_to_json(code)
    assert result == "[]"







def test_js_to_json_fix_kv_with_negative_numbers():
    code = "{'key': -1234567890}"
    result = js_to_json(code)
    assert result == "{'key': -1234567890}"

def test_js_to_json_fix_kv_with_negative_floats():
    code = "{'key': -1234567890.1234567890}"
    result = js_to_json(code)
    assert result == "{'key': -1234567890.1234567890}"



def test_js_to_json_fix_kv_with_null():
    code = "{'key': null}"
    result = js_to_json(code)
    assert result == "{'key': null}"

























