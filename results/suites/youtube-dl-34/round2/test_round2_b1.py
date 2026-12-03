import pytest
import re
from youtube_dl.utils import ExtractorError, js_to_json, UnavailableVideoError

def test_extractor_error_init_cause():
    cause = Exception("Test cause")
    error = ExtractorError("Test message", cause=cause)
    assert error.cause is cause

def test_extractor_error_init_video_id():
    error = ExtractorError("Test message", video_id="abc123")
    assert error.video_id == "abc123"

def test_extractor_error_init_with_cause_and_traceback():
    cause = Exception("Test cause")
    tb = "Test traceback"
    error = ExtractorError("Test message", cause=cause, tb=tb)
    assert error.cause is cause
    assert error.traceback == tb

def test_extractor_error_init_with_video_id_and_cause():
    cause = Exception("Test cause")
    error = ExtractorError("Test message", cause=cause, video_id="abc123")
    assert error.cause is cause
    assert error.video_id == "abc123"

def test_extractor_error_init_with_video_id_and_traceback():
    tb = "Test traceback"
    error = ExtractorError("Test message", tb=tb, video_id="abc123")
    assert error.traceback == tb
    assert error.video_id == "abc123"

def test_extractor_error_init_with_cause_and_traceback_and_video_id():
    cause = Exception("Test cause")
    tb = "Test traceback"
    error = ExtractorError("Test message", cause=cause, tb=tb, video_id="abc123")
    assert error.cause is cause
    assert error.traceback == tb
    assert error.video_id == "abc123"

def test_js_to_json_fix_kv_with_single_quoted_key():
    code = "{'key': 'value'}"
    expected = '{"key": "value"}'
    assert js_to_json(code) == expected

def test_js_to_json_fix_kv_with_double_quoted_key():
    code = '{"key": "value"}'
    expected = '{"key": "value"}'
    assert js_to_json(code) == expected

def test_js_to_json_fix_kv_with_empty_object():
    code = '{}'
    expected = '{}'
    assert js_to_json(code) == expected

def test_js_to_json_fix_kv_with_empty_array():
    code = '[]'
    expected = '[]'
    assert js_to_json(code) == expected

def test_js_to_json_fix_kv_with_negative_numbers():
    code = '{"key": -123}'
    expected = '{"key": -123}'
    assert js_to_json(code) == expected

def test_js_to_json_fix_kv_with_negative_floats():
    code = '{"key": -123.45}'
    expected = '{"key": -123.45}'
    assert js_to_json(code) == expected

def test_js_to_json_fix_kv_with_null():
    code = '{"key": null}'
    expected = '{"key": null}'
    assert js_to_json(code) == expected

def test_js_to_json_fix_kv_with_number():
    code = '{"key": 123}'
    expected = '{"key": 123}'
    assert js_to_json(code) == expected

def test_js_to_json_fix_kv_with_boolean():
    code = '{"key": true}'
    expected = '{"key": true}'
    assert js_to_json(code) == expected

def test_js_to_json_fix_kv_with_empty_string():
    code = '{"key": ""}'
    expected = '{"key": ""}'
    assert js_to_json(code) == expected

def test_js_to_json_with_valid_json():
    code = '{"key": "value"}'
    expected = '{"key": "value"}'
    assert js_to_json(code) == expected

def test_js_to_json_with_missing_quotes():
    code = "{key: 'value'}"
    expected = '{"key": "value"}'
    assert js_to_json(code) == expected

def test_js_to_json_with_nested_objects():
    code = '{"key": {"subkey": "subvalue"}}'
    expected = '{"key": {"subkey": "subvalue"}}'
    assert js_to_json(code) == expected

def test_js_to_json_with_arrays():
    code = '{"key": ["value1", "value2"]}'
    expected = '{"key": ["value1", "value2"]}'
    assert js_to_json(code) == expected

def test_js_to_json_with_true_value():
    code = '{"key": true}'
    expected = '{"key": true}'
    assert js_to_json(code) == expected

def test_js_to_json_with_false_value():
    code = '{"key": false}'
    expected = '{"key": false}'
    assert js_to_json(code) == expected

def test_js_to_json_with_nested_object():
    code = '{"key": {"subkey": "subvalue"}}'
    expected = '{"key": {"subkey": "subvalue"}}'
    assert js_to_json(code) == expected

def test_js_to_json_with_array():
    code = '{"key": ["value1", "value2"]}'
    expected = '{"key": ["value1", "value2"]}'
    assert js_to_json(code) == expected

def test_js_to_json_with_special_characters():
    code = '{"key": "value with special characters: !@#$%^&*()"}'
    expected = '{"key": "value with special characters: !@#$%^&*()"}'
    assert js_to_json(code) == expected

def test_js_to_json_with_unicode():
    code = '{"key": "value with unicode: \u2603"}'
    expected = '{"key": "value with unicode: \u2603"}'
    assert js_to_json(code) == expected

def test_js_to_json_with_large_numbers():
    code = '{"key": 12345678901234567890}'
    expected = '{"key": 12345678901234567890}'
    assert js_to_json(code) == expected

def test_js_to_json_with_floats():
    code = '{"key": 123.456}'
    expected = '{"key": 123.456}'
    assert js_to_json(code) == expected

def test_js_to_json_with_true_false():
    code = '{"key": true, "key2": false}'
    expected = '{"key": true, "key2": false}'
    assert js_to_json(code) == expected

def test_js_to_json_with_nested():
    code = '{"key": {"subkey": {"subsubkey": "subsubvalue"}}}'
    expected = '{"key": {"subkey": {"subsubkey": "subsubvalue"}}}'
    assert js_to_json(code) == expected

def test_js_to_json_with_arrays():
    code = '{"key": ["value1", {"subkey": "subvalue"}, "value2"]}'
    expected = '{"key": ["value1", {"subkey": "subvalue"}, "value2"]}'
    assert js_to_json(code) == expected
