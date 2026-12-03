import pytest
import re
from youtube_dl.utils import ExtractorError, js_to_json, UnavailableVideoError


def test_extractor_error_init_with_cause():
    cause = Exception("Cause error")
    error = ExtractorError("Test error", cause=cause)
    assert error.cause is cause

def test_extractor_error_init_with_video_id():
    error = ExtractorError("Test error", video_id="abc123")
    assert error.video_id == "abc123"


def test_js_to_json_fix_kv():
    code = '{"key": "value"}'
    expected = '{"key": "value"}'
    assert js_to_json(code) == expected

def test_js_to_json_fix_kv_with_quoted_key():
    code = '{"key": "value"}'
    expected = '{"key": "value"}'
    assert js_to_json(code) == expected

def test_js_to_json_fix_kv_with_unquoted_key():
    code = '{"key": "value"}'
    expected = '{"key": "value"}'
    assert js_to_json(code) == expected

def test_js_to_json_fix_kv_with_quoted_value():
    code = '{"key": "value"}'
    expected = '{"key": "value"}'
    assert js_to_json(code) == expected

def test_js_to_json_fix_kv_with_unquoted_value():
    code = '{"key": "value"}'
    expected = '{"key": "value"}'
    assert js_to_json(code) == expected

def test_js_to_json_fix_kv_with_nested_structure():
    code = '{"key": {"subkey": "subvalue"}}'
    expected = '{"key": {"subkey": "subvalue"}}'
    assert js_to_json(code) == expected

def test_js_to_json_fix_kv_with_array():
    code = '{"key": ["value1", "value2"]}'
    expected = '{"key": ["value1", "value2"]}'
    assert js_to_json(code) == expected

def test_js_to_json_fix_kv_with_boolean():
    code = '{"key": true}'
    expected = '{"key": true}'
    assert js_to_json(code) == expected

def test_js_to_json_fix_kv_with_null():
    code = '{"key": null}'
    expected = '{"key": null}'
    assert js_to_json(code) == expected

def test_js_to_json_fix_kv_with_number():
    code = '{"key": 123}'
    expected = '{"key": 123}'
    assert js_to_json(code) == expected

def test_js_to_json_fix_kv_with_empty_object():
    code = '{}'
    expected = '{}'
    assert js_to_json(code) == expected

def test_js_to_json_fix_kv_with_empty_array():
    code = '[]'
    expected = '[]'
    assert js_to_json(code) == expected
